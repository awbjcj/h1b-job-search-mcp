# H-1B Job Search MCP 使用指南

[English](USAGE_GUIDE.md) · [项目主页](README.zh-CN.md)

## 查询流程

1. **加载披露数据。** 输入“加载最新的 H-1B 披露数据”，或调用 `load_h1b_data`。想查看特定披露期时，同时提供财年 `year` 与季度 `quarter`。
2. **缩小范围。** 输入“查找华盛顿州的软件工程岗位历史记录，工资至少 12 万美元，排除派遣机构”。可以按职位、城市、州或工资过滤。
3. **研究雇主。** 输入“查询这家公司的最新财年累计 LCA 数据”。`get_company_stats` 返回一份快照里的案件、裁定状态、工资和常见岗位。
4. **导出结果。** 用 `export_results` 把筛选后的记录写入服务端缓存目录的 CSV。客户端如果只显示服务端文件路径，需要从运行服务的主机或挂载卷取得文件。

## 如何看财年累计数据

![同一财年的快照逐季扩大覆盖范围，新的财年从 Q1 重新累计](docs/diagrams/disclosure-snapshots.zh-CN.svg)

[打开覆盖时段大图](docs/diagrams/disclosure-snapshots.zh-CN.html)。

美国联邦财年 Q1 是 10–12 月，Q2 是 1–3 月，Q3 是 4–6 月，Q4 是 7–9 月。“FY2025 through Q3 (cumulative)”表示从该财年 Q1 到 Q3 的累计快照。劳工部按案件编号保留披露时最近的裁定。重叠时段的计数不能用加减法换算成单季度新申报数。[美国劳工部数据与发布说明](https://www.dol.gov/agencies/eta/foreign-labor/performance)

| 响应字段 | 怎么用 |
| --- | --- |
| `display_label` | 用作图表横轴标签，保留累计含义。 |
| `lca_case_count` | 当期快照中匹配雇主的案件数。 |
| `count_basis`、`count_scope` | 解释统计口径及覆盖范围。 |
| `missing_periods` | 该期快照未能加载，图表应留空。 |
| `filing_count`、`period` | 旧客户端兼容字段，含义仍是累计快照。 |

披露快照可用但没有雇主匹配时，`lca_case_count` 为零。阅读结果时区分劳工部对 LCA 的裁定、签证审批和当前招聘政策。LCA 工资也可能与实际 offer 的总薪酬不同。

## 排查常见问题

- **服务在线但还没有数据。** 启动预热在后台运行。用 `get_available_data` 看当前披露期，或手动重新加载。
- **没有匹配结果。** 放宽职位关键词或城市、工资条件，检查雇主在披露文件中使用的法人名称。
- **结果过多。** 加上城市或州，并设置 `max_results`。搜索仍会返回符合条件的总数。
