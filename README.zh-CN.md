# H-1B Job Search MCP 服务

[English](README.md)

在 MCP 客户端中查询美国劳工部公开的历史劳工状况申请（LCA）。你可以按职位、地点或工资筛选记录，查询雇主，或将结果导出为 CSV。找到感兴趣的雇主后，请去招聘官网确认当前空缺和签证支持政策。

## 数据与架构

![MCP 工具选择披露期，通过 SQLite 查询记录，缺少索引时启动独立导入进程](docs/diagrams/service-architecture.zh-CN.svg)

[打开架构大图](docs/diagrams/service-architecture.zh-CN.html) · [磁盘查询与部署](docs/memory-architecture.zh-CN.md)

每份披露文件覆盖从联邦财年开始到披露季度结束的时段。同一快照按案件编号保留最新裁定。LCA 记录可作为雇主研究线索。签证获批情况和现有岗位空缺需要另行核实。[美国劳工部披露数据](https://www.dol.gov/agencies/eta/foreign-labor/performance)

## 用自然语言开始查询

- “加载最新的 H-1B 披露数据。”
- “查找加州软件工程岗位的历史 LCA 记录，工资门槛为 15 万美元，排除人力派遣机构。”
- “按披露快照列出这家公司的财年累计 LCA 案件数。”

[中文使用指南](USAGE_GUIDE.zh-CN.md) · [客户端连接配置](docs/LLM_INTEGRATION.zh-CN.md)

## MCP 工具

| 工具 | 用途与常见参数 |
| --- | --- |
| `load_h1b_data` | 下载或打开披露。省略 `year` 和 `quarter` 可查找最新一期。也可同时指定两者，用 `force_download` 强制重新下载。 |
| `search_h1b_jobs` | 按 `job_role`、`city`、`state`、`min_wage` 筛选历史记录。`max_results` 默认为 50，可设为 0 至 1,000。`skip_agencies` 默认为 `true`。 |
| `get_company_stats` | 查询 `company_name` 的单期统计。默认使用最新可用快照，也可同时指定 `year` 和 `quarter`。 |
| `get_company_sponsorship_trend` | 按新到旧返回最近六个披露期的公司统计。绘图使用 `display_label` 和 `lca_case_count`。 |
| `get_top_sponsors` | 按当前快照的案件数对雇主排序。`limit` 默认为 20，可设为 0 至 1,000。可设置 `exclude_agencies`。 |
| `export_results` | 按职位、城市和州筛选记录并写入 CSV。可指定 `filename`，`max_results` 默认为 1,000。 |
| `get_available_data` | 查看已知披露期、已准备好的缓存和当前加载的版本。 |
| `ask` | 用英文提示词识别常见查询。使用中文时，可请助手调用上面的结构化工具。 |

`filing_count` 是累计案件数的兼容字段，`period` 是简短的披露期标识。`count_basis` 和 `count_scope` 描述统计口径。缺少快照时，该期列在 `missing_periods`。如果披露可用但该雇主没有匹配记录，该期的计数为零。

## 本地运行

```bash
git clone https://github.com/awbjcj/h1b-job-search-mcp.git
cd h1b-job-search-mcp
uv sync --frozen
uv run python src/server.py
```

在客户端选择 Streamable HTTP，连接 `http://127.0.0.1:8000/mcp`。本地可用 `H1B_HOST` 和 `H1B_PORT` 调整监听地址与端口。与 Résumé Tailor Harness 一起运行时，根仓库的 `make full-stack` 默认把 MCP 服务放在 `127.0.0.1:8001`。Docker 和 Railway 的存储及健康检查说明见[部署说明](docs/memory-architecture.zh-CN.md#railway-部署)。

源代码使用 [MIT 许可证](LICENSE)。披露数据由美国劳工部发布。
