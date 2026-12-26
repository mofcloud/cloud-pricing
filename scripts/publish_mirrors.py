"""Mirror today's snapshot to Hugging Face and Kaggle (latest only, no history).
Needs HF_TOKEN and KAGGLE_API_TOKEN in the env; --dry-run only stages files."""
import datetime, gzip, json, glob, os, shutil, subprocess, sys, tempfile, time

FILES = glob.glob("data/*.csv") + ["data/changes.json", "data/meta.json", "release/instance-regions.csv.gz"]


def stage(card, d):
    for f in FILES:
        shutil.copy(f, d)  # flat layout; a missing file raises, so we never mirror a partial snapshot
    shutil.copy(card, os.path.join(d, os.path.basename(card)))


def huggingface(dry):
    with tempfile.TemporaryDirectory() as d:
        stage("hf/README.md", d)
        print("hf:", sorted(os.listdir(d)))
        if dry:
            return
        from huggingface_hub import HfApi
        api = HfApi()
        api.create_repo("mofcloud/cloud-pricing", repo_type="dataset", exist_ok=True)
        api.upload_folder(repo_id="mofcloud/cloud-pricing", repo_type="dataset", folder_path=d,
                          delete_patterns="*", commit_message="data: " + datetime.date.today().isoformat())
        api.super_squash_history("mofcloud/cloud-pricing", repo_type="dataset")  # no history is published


def kaggle(dry):
    with tempfile.TemporaryDirectory() as d:
        stage("kaggle/dataset-metadata.json", d)
        # Kaggle unpacks .gz on its side and the metadata names the plain file, so upload it unpacked
        gz = os.path.join(d, "instance-regions.csv.gz")
        with gzip.open(gz) as src, open(gz[:-3], "wb") as dst:
            shutil.copyfileobj(src, dst)
        os.remove(gz)
        print("kaggle:", sorted(os.listdir(d)))
        if dry:
            return
        ref = "dongxunyin/cloud-pricing"
        exists = subprocess.run(["kaggle", "datasets", "status", ref], capture_output=True).returncode == 0
        if exists:  # -d drops older versions so they stop being downloadable
            cmd = ["version", "-p", d, "-d", "-m", "data: " + datetime.date.today().isoformat()]
        else:
            cmd = ["create", "-p", d, "--public"]
        subprocess.run(["kaggle", "datasets", *cmd], check=True)
        # `version` does not touch title/description/cover; --update pushes them (and resource docs). Cover is
        # picked up by name from the metadata dir, so it goes here and not into the data upload above.
        with tempfile.TemporaryDirectory() as md:
            # the update API wants the server's own license name, not the "CC-BY-4.0" that create accepts,
            # so copy the licenses from the dataset's current metadata
            subprocess.run(["kaggle", "datasets", "metadata", ref, "-p", md], check=True)
            with open(os.path.join(md, "dataset-metadata.json"), encoding="utf-8-sig") as f:
                cur = json.load(f)
            meta = json.load(open("kaggle/dataset-metadata.json"))
            meta["licenses"] = (cur.get("info") or cur).get("licenses") or meta["licenses"]
            with open(os.path.join(md, "dataset-metadata.json"), "w") as f:
                json.dump(meta, f)
            shutil.copy("kaggle/cover.png", os.path.join(md, "dataset-cover-image.png"))
            # right after a new version the files may still be processing ("invalid GCS URL"): wait and retry
            for wait in (0, 60, 180):
                time.sleep(wait)
                if subprocess.run(["kaggle", "datasets", "metadata", ref, "--update", "-p", md]).returncode == 0:
                    break
            else:
                print("kaggle metadata update failed 3 times", file=sys.stderr)
        # starter notebook: pushing re-runs it on Kaggle against today's data
        subprocess.run(["kaggle", "kernels", "push", "-p", "kaggle/notebook"])  # not fatal: 403 until the account is phone-verified


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    failed = []
    for job in (huggingface, kaggle):  # one failing must not skip the other
        try:
            job(dry)
        except Exception as e:
            print(f"{job.__name__} failed: {type(e).__name__}: {e}", file=sys.stderr)
            failed.append(job.__name__)
    sys.exit(1 if failed else 0)
