"""Build the English and Simplified Chinese H-1B documentation figures."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAPER, INK, MUTED = "#f6f8fb", "#182026", "#576773"
TEAL, TEAL_TINT, RULE = "#08708a", "#e6f7fa", "#cbd2d9"
FONT = "Geist, 'Microsoft YaHei', 'PingFang SC', 'Noto Sans SC', sans-serif"


def text(x, y, value, size=16, weight=400, color=INK):
    return (
        f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" fill="{color}">{escape(value)}</text>'
    )


def card(x, y, role, title, detail, focus=False):
    fill, stroke = (TEAL_TINT, TEAL) if focus else ("#ffffff", RULE)
    return (
        f'<rect x="{x}" y="{y}" width="240" height="112" rx="8" fill="{fill}" stroke="{stroke}"/>'
        + text(x + 16, y + 26, role, 13, 600, TEAL if focus else MUTED)
        + text(x + 16, y + 54, title, 23, 600)
        + text(x + 16, y + 83, detail, 15, 400, MUTED)
    )


def arrow(path, optional=False):
    dash = ' stroke-dasharray="6,5"' if optional else ""
    return f'<path d="{path}" fill="none" stroke="{MUTED}" stroke-width="2" marker-end="url(#arrow)"{dash}/>'


def edge_label(x, y, value, width):
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="20" fill="{PAPER}"/>'
        + text(x + width / 2, y + 15, value, 13, 600, MUTED).replace(
            "<text ", '<text text-anchor="middle" ', 1
        )
    )


def render(slug, title, description, body, chinese):
    stem = slug + (".zh-CN" if chinese else "")
    locale = "zh-CN" if chinese else "en"
    (ROOT / f"{stem}.html").write_text(
        f'''<!doctype html>
<html lang="{locale}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<style>
body {{ margin: 0; color: {INK}; background: {PAPER}; }}
main {{ max-width: 1280px; margin: auto; }}
.diagram-container {{ overflow-x: auto; }}
svg {{ display: block; width: 100%; min-width: 1280px; height: auto; }}
@media print {{ .diagram-container {{ overflow-x: visible; }} svg {{ min-width: 0; }} }}
</style></head><body><main><div class="diagram-container">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" role="img" aria-labelledby="{stem}-title {stem}-desc">
<title id="{stem}-title">{escape(title)}</title>
<desc id="{stem}-desc">{escape(description)}</desc>
<defs><marker id="arrow" markerWidth="7" markerHeight="6" refX="6" refY="3" orient="auto"><polygon points="0 0, 7 3, 0 6" fill="{MUTED}"/></marker></defs>
<rect width="1280" height="720" fill="{PAPER}"/>
{text(44, 67, title, 34, 600)}
{text(44, 105, description, 17, 400, MUTED)}
{body}
</svg></div></main></body></html>
''',
        encoding="utf-8",
    )


def architecture(chinese):
    def t(en, zh):
        return zh if chinese else en

    routes = [
        arrow("M284 256 H360"),
        arrow("M600 256 H676"),
        arrow("M916 256 H992"),
        arrow("M456 312 V424", optional=True),
        arrow("M504 312 V352 Q504 360 512 360 H788 Q796 360 796 368 V424", optional=True),
        arrow("M916 480 H1104 Q1112 480 1112 472 V312"),
    ]
    nodes = [
        card(44, 200, t("CLIENT", "客户端"), t("MCP client", "MCP 客户端"), t("Assistant or résumé app", "助手或简历应用")),
        card(360, 200, "FASTMCP", t("Tool server", "工具服务"), t("Selects the period", "选择披露期"), focus=True),
        card(676, 200, "SQLITE", t("Query engine", "披露数据查询"), t("Filters and aggregates", "用 SQL 筛选和汇总")),
        card(992, 200, t("VOLUME", "存储卷"), t("Snapshot indexes", "快照索引"), t("Six fiscal quarters", "最近六个财季")),
        card(360, 424, t("SOURCE", "来源"), t("U.S. Labor Dept.", "美国劳工部"), t("Fiscal-year-to-date XLSX", "财年累计 XLSX")),
        card(676, 424, t("SUBPROCESS", "独立进程"), t("Index builder", "披露数据导入"), t("Publishes SQLite", "构建并发布索引")),
    ]
    labels = [
        edge_label(292, 228, "MCP", 60),
        edge_label(608, 228, "SQL", 60),
        edge_label(924, 228, t("READ", "读取"), 60),
        edge_label(356, 368, t("DOWNLOAD", "下载"), 92),
        edge_label(592, 332, t("START IMPORT", "启动导入"), 128),
        edge_label(970, 452, t("PUBLISH", "发布"), 80),
        f'<line x1="44" y1="594" x2="1232" y2="594" stroke="{RULE}"/>',
        text(44, 629, t("Solid · Tool calls and index access", "实线 · 工具调用与索引读写"), 15, 600, MUTED),
        text(440, 629, t("Dashed · Download and import when needed", "虚线 · 按需下载或导入"), 15, 600, MUTED),
        text(44, 670, t("Startup warms the cache in the background. The health endpoint stays available while data loads.", "服务启动后在后台预热缓存。加载期间仍可访问健康检查端点。"), 16, 400, MUTED),
    ]
    render(
        "service-architecture", t("H-1B disclosure service", "H-1B 披露数据服务"),
        t("Tools query disk-backed snapshots. A separate process builds missing indexes.",
          "工具查询磁盘上的披露快照，缺少索引时由独立进程构建。"),
        "\n".join(routes + nodes + labels), chinese,
    )


def snapshots(chinese):
    def t(en, zh):
        return zh if chinese else en

    lines = [
        text(344, 176, t("ONE FISCAL YEAR", "同一财年"), 15, 600, MUTED),
        text(1056, 176, t("NEXT FISCAL YEAR", "下一财年"), 15, 600, TEAL),
        f'<line x1="1016" y1="152" x2="1016" y2="548" stroke="{RULE}"/>',
    ]
    for column, quarter in enumerate(("Q1", "Q2", "Q3", "Q4", "Q1")):
        x = 344 + 168 * column + (40 if column == 4 else 0)
        lines.append(text(x + 12, 222, quarter, 17, 600))
    for row, quarter in enumerate(("Q1", "Q2", "Q3", "Q4")):
        y = 248 + row * 64
        lines.append(text(44, y + 28, t(f"Through {quarter}", f"累计至 {quarter}"), 19, 600))
        lines.append(f'<rect x="344" y="{y}" width="{144 + 168 * row}" height="40" rx="6" fill="{TEAL_TINT}" stroke="{TEAL}"/>')
    lines.extend([
        text(44, 532, t("Next FY through Q1", "下一财年累计至 Q1"), 19, 600),
        f'<rect x="1056" y="504" width="144" height="40" rx="6" fill="{TEAL_TINT}" stroke="{TEAL}"/>',
        f'<line x1="44" y1="592" x2="1232" y2="592" stroke="{RULE}"/>',
        text(44, 632, t("Bars show the time covered. Each snapshot keeps the latest determination per case.", "色条表示覆盖时段，每份快照按案件编号保留当时最新的裁定。"), 17, 400, MUTED),
        text(44, 668, t("For a chart, use display_label and lca_case_count. Leave missing periods as gaps.", "绘图请使用 display_label 与 lca_case_count；缺失的披露期保留为空。"), 17, 400, MUTED),
    ])
    render(
        "disclosure-snapshots", t("How LCA snapshots overlap", "LCA 快照的覆盖时段"),
        t("Each disclosure covers the fiscal year through its reporting quarter. Coverage starts again in the next Q1.",
          "每份披露覆盖从财年开始到当季结束的时间。进入下一财年 Q1 后重新累计。"),
        "\n".join(lines), chinese,
    )


if __name__ == "__main__":
    for chinese in (False, True):
        architecture(chinese)
        snapshots(chinese)
