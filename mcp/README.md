# MofCloud 云价格比价 MCP（MofCloud Pricing）

## 服务介绍

免费查询 15 家云厂商的官方目录价：服务器、GPU、云盘、流量、公网 IP、数据库，每日更新。

MofCloud Pricing 用各家云厂商的官方目录价，回答"同样配置哪家云最便宜"。覆盖阿里云、腾讯云、华为云、火山引擎、百度智能云、UCloud，以及 AWS、Azure、Google Cloud、Oracle Cloud、Linode、Vultr 和国内云的国际站。

- 按配置比价：给出 CPU、内存、计费方式和地域，返回每家云最便宜的一款。
- GPU：按每卡每小时价格排序（A100、H100、4090 等）。
- 云盘、快照：按每 GiB 每月价格比较，可按 IOPS 筛选。
- 网络：出网流量费、固定带宽月费、公网 IP 月费。
- 数据库：MySQL、PostgreSQL 等托管数据库价格。
- 价格变动：最近新上、下架、涨价、降价的实例规格。

价格统一折算成美元，每天从各家官方价格页同步，每条结果都带同步时间和官方来源链接。均为目录价，不含折扣。服务只读，无需注册和密钥。

示例问题：
1. 新加坡 4 核 16G 的 Linux 服务器，按量付费，哪家云最便宜？
2. 把各家云的 H100 按每卡每小时价格排个序。
3. 每月从香港出网 10 TB 流量，阿里云、腾讯云、AWS 各要多少钱？

## 服务配置

远程服务（Streamable HTTP），无需安装，无需鉴权：

```json
{
  "mcpServers": {
    "mofcloud-pricing": {
      "type": "streamable_http",
      "url": "https://mcp.mofcloud.com/"
    }
  }
}
```

## 链接

- 文档：https://mofcloud.com/mcp
- 隐私政策：https://mofcloud.com/privacy
- 开放数据（CC BY 4.0）：https://github.com/mofcloud/cloud-pricing
- 支持：support@mofcloud.com
