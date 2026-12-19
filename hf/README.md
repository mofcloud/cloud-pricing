---
license: cc-by-4.0
pretty_name: Cloud Pricing (AWS, Azure, GCP, Alibaba, Tencent, Huawei and more)
language:
- en
size_categories:
- 100K<n<1M
tags:
- cloud-pricing
- finops
- aws
- azure
- gcp
- alibaba-cloud
- tencent-cloud
- huawei-cloud
- gpu
- tabular
configs:
- config_name: instances
  data_files: instances.csv
  default: true
- config_name: gpu-instances
  data_files: gpu-instances.csv
- config_name: instance-regions
  data_files: instance-regions.csv.gz
- config_name: disks
  data_files: disks.csv
- config_name: egress
  data_files: egress.csv
- config_name: bandwidth
  data_files: bandwidth.csv
- config_name: public-ip
  data_files: public-ip.csv
---

# Cloud Pricing Data: AWS, Azure, GCP, Alibaba, Tencent, Huawei and more

Daily-updated, open data on **VM, GPU, block storage, egress, bandwidth and public IP prices**
from 15 cloud price catalogs, normalized to USD with the original currency kept.

Maintained by [MofCloud](https://mofcloud.com/tools). Browse and compare the same prices with the
[MofCloud cloud price comparison tools](https://mofcloud.com/tools).
Source code and field documentation: [github.com/mofcloud/cloud-pricing](https://github.com/mofcloud/cloud-pricing).

This dataset is refreshed daily and holds **only the latest snapshot**; there is no history here.

- 11,000+ instance types, 190,000+ region-level on-demand / spot prices
- Chinese clouds side by side with the US hyperscalers: Alibaba Cloud, Tencent Cloud, Huawei Cloud, Volcengine, Baidu AI Cloud, UCloud
- Plain CSV, one file per topic

## Files

| File | Rows | What it is |
|---|---|---|
| `instances.csv` | ~11k | One row per provider and instance type: specs, cheapest on-demand price and its region, cheapest spot, cheapest reserved |
| `gpu-instances.csv` | ~700 | The GPU / AI accelerator subset of `instances.csv` (H100, H200, B200, A100, L40S, L4, T4, MI300X, Ascend, Inferentia, Trainium...) |
| `instance-regions.csv.gz` | ~190k | Every instance type in every region: on-demand price in USD and original currency, spot price |
| `disks.csv` | ~2k | Block storage price per GiB-month, per disk type and region |
| `egress.csv` | ~500 | Internet egress (data transfer out) per region |
| `bandwidth.csv` | ~160 | Fixed-bandwidth (per Mbps) pricing, common on Chinese clouds |
| `public-ip.csv` | ~600 | Public / elastic IP price, bound and idle |
| `changes.json` | | Price changes detected over the last 30 days |
| `meta.json` | | Sync timestamp and row counts for this snapshot |

All prices are list prices before discounts, without OS license or tax. USD values for non-USD
catalogs are converted with the daily exchange rate of the sync. A blank cell means the price is not offered.
Column definitions are in the [GitHub README](https://github.com/mofcloud/cloud-pricing#fields).

## License and attribution

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use it for anything, including commercial work, with credit:

> Data from MofCloud (https://mofcloud.com/tools), CC BY 4.0.

Also on [GitHub](https://github.com/mofcloud/cloud-pricing) and [Kaggle](https://www.kaggle.com/datasets/dongxunyin/cloud-pricing).
AI agents can query the same data through the free MCP server at https://mcp.mofcloud.com/.
