# H-1B documentation figures

| Figure | English | 简体中文 |
| --- | --- | --- |
| Service architecture / 服务架构 | [HTML](service-architecture.html) · [SVG](service-architecture.svg) | [HTML](service-architecture.zh-CN.html) · [SVG](service-architecture.zh-CN.svg) |
| Fiscal-year coverage / 财年累计覆盖时段 | [HTML](disclosure-snapshots.html) · [SVG](disclosure-snapshots.svg) | [HTML](disclosure-snapshots.zh-CN.html) · [SVG](disclosure-snapshots.zh-CN.svg) |

The wide figures use the Teal & Ink palette from the companion Résumé Tailor
Harness. The service figure groups period selection and tool handling in one
process; the importer runs as a subprocess. The shaded bars in the second
figure encode time coverage. Data definitions come from the [Department of Labor](https://www.dol.gov/agencies/eta/foreign-labor/performance).

Run `python docs/diagrams/generate.py` from the repository root. Check the HTML
with Diagram Design's `self_check.py` and `verify_geometry.py`. Regenerate the
README images using `export_svg.py <file.html> <file.svg> --system-fonts`.

两套图示采用配套简历应用的 Teal & Ink 配色。架构图将披露期选择和工具请求归入同一服务进程，导入工作在子进程执行。第二张图的色条表示时段覆盖。修改文字或布局后，请重新生成、检查并导出中英文图示。
