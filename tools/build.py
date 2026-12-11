"""Rebuild the static site and GitHub Markdown with Python's standard library."""

import json
from collections import defaultdict
from html import escape
from pathlib import Path
from string import Template


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DATA = json.loads((SITE / "portfolio.json").read_text(encoding="utf-8"))
AUTHOR = DATA["name"]
WORKBENCH_DEMO = "https://ai-novel-tool.vercel.app/demo.html"
ALIASES = json.loads((SITE / "aliases.json").read_text(encoding="utf-8"))
PAGE = Template((SITE / "page.html").read_text(encoding="utf-8"))
LICENSE_NOTE = "MIT 适用于本站源码、公开版技能说明及随附示例。作品名、成绩、第三方商标和署名用于介绍相应成果。影视作品、平台后台原图、案例视频及第三方技能原包的权利归各权利人。"
EDITION_NOTE = "这五份是从制作经验重新编写的可安装公开版，使用原创小例子。下方另列实际工作中维护、适配与整理的技能及历史名称。"
SOURCE_NOTE = "作品播放量、榜单和职责按个人作品履历整理，奖项按获奖记录整理。榜单为作品曾取得的名次。后台两项指标按同一张截图的原始标签转录。"


def write(path, content):
    destination = ROOT / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content.rstrip() + "\n", encoding="utf-8")


def page(filename, title, description, body):
    items = [("index.html", "首页"), ("achievements.html", "个人成绩"), ("skills.html", "技能与开源")]
    links = []
    for href, label in items:
        selected = ' aria-current="page"' if href == filename else ""
        if filename.startswith("qiutian-") and href == "skills.html":
            selected = ' aria-current="location"'
        links.append(f'<a href="./{href}"{selected}>{label}</a>')
    canonical = DATA["homepage"] + ("" if filename == "index.html" else filename)
    write(filename, PAGE.substitute(title=escape(title), description=escape(description),
                                    nav="".join(links), content=body, updated=DATA["updated"],
                                    repository=escape(DATA["repository"], quote=True),
                                    author=escape(AUTHOR), canonical=escape(canonical),
                                    share_image=escape(DATA["homepage"] + "site/cover.jpg")))


def section(anchor, title, content, aside=""):
    return (f'<section id="{anchor}" class="section"><div class="section-head">'
            f'<h2>{escape(title)}</h2>{aside}</div>{content}</section>')


def navigation(anchors):
    return '<div class="jump">' + "".join(f'<a href="#{anchor}">{label}</a>' for anchor, label in anchors) + "</div>"


def subpage(title, lead, anchors):
    return (f'<header class="subpage"><h1>{escape(title)}</h1><p>{escape(lead)}</p>'
            f'{navigation(anchors)}</header>')


def work_cards():
    cards = []
    for work in DATA["works"]:
        w = {k: escape(v) for k, v in work.items()}
        cards.append(f'''<article class="work"><p class="tag">{w["role"]}</p>
          <h3>《{w["title"]}》</h3><p class="explain">{w["responsibilities"]}</p>
          <div class="work-numbers"><div><p class="metric">{w["number"]}<small>{w["unit"]}</small></p>
          <p class="meta">{w["metric"]}</p></div><p class="badge-line">{w["rank"]}</p></div></article>''')
    return '<div class="work-grid">' + "".join(cards) + "</div>"


def dashboard():
    d = {k: escape(v) for k, v in DATA["dashboard"].items()}
    return f'''<div class="stats"><div><h3>{d["title"]}</h3><span class="tag">{d["filters"]}</span></div>
      <dl><dt>播放量</dt><dd>{d["plays"]}</dd></dl><dl><dt>累计收藏量</dt><dd>{d["favorites"]}</dd></dl></div>
      <p class="note">{d["scope"]} {d["attribution"]}</p>'''


def project_cards():
    cards = []
    for title, role, detail in DATA["projects"]:
        cards.append(f'<article class="project"><span class="tag">{escape(role)}</span>'
                     f'<h3>{escape(title)}</h3><p>{escape(detail)}</p></article>')
    return '<div class="two-col">' + "".join(cards) + '</div>'


def award_list():
    return '<div class="honors">' + "".join(
        f'<article class="honor"><h3>{escape(title)}</h3><p>{escape(detail)}</p></article>'
        for title, detail in DATA["awards"]) + '</div>'


def skill_cards():
    cards = []
    for slug, title, description, role in DATA["editions"]:
        cards.append(f'<article class="tool"><span class="tag">{escape(role)}</span><h3>'
                     f'<a href="./{slug}.html">{escape(title)}</a></h3><p>{escape(description)}</p>'
                     f'<a class="sample-link" href="./skills/{slug}/SKILL.md" download="{slug}.md">下载技能 Markdown ↓</a></article>')
    return '<div class="tools">' + "".join(cards) + '</div>'


def groups():
    result = defaultdict(list)
    for group, slug, title, detail, relationship in DATA["catalog"]:
        result[group].append((slug, title, detail, relationship))
    return result


def catalog():
    blocks = []
    for group, entries in groups().items():
        rows = []
        for slug, title, detail, relationship in entries:
            rows.append(f'<div class="catalog-item"><div><strong>{escape(title)}</strong>'
                        f'<code>{escape(slug)}</code></div><p><b>{escape(relationship)}</b> · {escape(detail)}</p></div>')
        blocks.append(f'<div class="catalog-group"><h3>{escape(group)}</h3>{"".join(rows)}</div>')
    aliases = "".join(f'<li>{escape(title)}<br><code>{escape(slug)}</code></li>' for slug, title in ALIASES)
    return ("".join(blocks) + f'<details><summary>查看 {len(ALIASES)} 个旧名称兼容入口</summary>'
            f'<ul class="aliases">{aliases}</ul></details>')


def sources():
    rows = []
    for title, description, url in DATA["upstream"]:
        link = f' <a href="{escape(url)}">上游仓库 ↗</a>' if url else ""
        rows.append(f'<article class="honor"><h3>{escape(title)}</h3><p>{escape(description)}{link}</p></article>')
    return "".join(rows)


def skill_document(text):
    # Public skill sources use paragraphs, headings, flat lists and pipe tables.
    import re
    body = text.split("---\n", 2)[2]
    lines = iter(body.rstrip().splitlines())
    blocks, pending, mode = [], [], None

    def flush():
        if mode == "table":
            rows = []
            for i, row in enumerate(pending):
                cells = [cell.strip() for cell in row.strip("|").split("|")]
                if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                    continue
                tag = "th" if i == 0 else "td"
                rows.append("<tr>" + "".join(f"<{tag}>{escape(v)}</{tag}>" for v in cells) + "</tr>")
            if rows:
                blocks.append('<div class="table-wrap"><table>' + "".join(rows) + '</table></div>')
        elif mode in ("ol", "ul"):
            blocks.append(f"<{mode}>" + "".join(f"<li>{escape(v)}</li>" for v in pending) + f"</{mode}>")
        elif mode == "p":
            blocks.append("<p>" + escape(" ".join(pending)) + "</p>")
        pending.clear()

    for line in lines:
        line = line.strip()
        if line.startswith("# ") or not line:
            flush()
            mode = None
            continue
        if line.startswith("## "):
            flush()
            mode = None
            blocks.append(f"<h2>{escape(line[3:])}</h2>")
            continue
        if line.startswith("|"):
            kind, value = "table", line
        elif re.match(r"^\d+\. ", line):
            kind, value = "ol", line.split(". ", 1)[1]
        elif line.startswith("- "):
            kind, value = "ul", line[2:]
        else:
            kind, value = "p", line
        if kind != mode:
            flush()
            mode = kind
        pending.append(value)
    flush()
    return "".join(blocks)


def build_html():
    hero = f'''<section class="hero" aria-labelledby="creator-name">
      <div class="hero-art"><img src="./site/studio.jpg" width="1600" height="800"
        alt="" fetchpriority="high"></div>
      <div class="hero-copy"><p class="kicker">{escape(DATA["role"])}</p>
      <h1 class="name" id="creator-name" lang="en">{escape(AUTHOR)}</h1>
      <p class="intro">{escape(DATA["intro"])}</p><div class="actions">
      <a class="button" href="{WORKBENCH_DEMO}">免上传看分镜案例 →</a>
      <a class="text-link" href="#works">看代表作 ↓</a>
      <a class="text-link" href="./skills.html">取用开源技能 →</a></div>
      <p class="intro">工作联系 · <a href="mailto:{escape(DATA['contact_email'], quote=True)}">{escape(DATA['contact_email'])}</a></p></div></section>'''
    highlights = f'''<dl class="highlights" aria-label="作品与荣誉">
      <div><dt>两部代表作累计播放</dt><dd>{escape(DATA["work_total"])}</dd></div>
      <div><dt>MIT 开源技能</dt><dd>{len(DATA["editions"])} 份</dd></div>
      <div><dt>飞书 AI 先锋未来人才大赛 · 团队</dt><dd>全国总决赛金奖</dd></div></dl>'''
    works = section("works", "两部代表作", work_cards(), '<a class="text-link" href="./achievements.html">完整创作履历 →</a>')
    metrics = section("dashboard", "团队后台记录", dashboard())
    home_skills = section("open", "剧组的开源技能", skill_cards(),
                          '<a class="text-link" href="./skills.html">技能目录与来源 →</a>')
    team = section("team", "一人剧组", '<div class="prose"><p>一位人类总导演和剧本、资产、分镜三位 AI 队员协作。我参与设计了从选题到剪辑的六个环节，关键产物交由人审。</p><p>团队在 2026 年飞书 AI 先锋未来人才大赛获得全国总决赛金奖、最佳人气奖和真实落地奖。</p></div>')
    page("index.html", f"{AUTHOR} · AI 短剧与开源技能", DATA["intro"],
         hero + highlights + works + home_skills + team + metrics)

    lead = subpage("个人成绩", "两部上线短剧、制作工具、研究与运营，以及在校期间获得的奖项。",
                   [("works", "代表作"), ("dashboard", "后台数据"), ("projects", "项目"), ("awards", "荣誉"), ("education", "教育")])
    education = "".join(f"<p>{escape(v)}</p>" for v in DATA["education"])
    works_overview = section("works", "两部代表作", work_cards(), f'<p>累计播放 {escape(DATA["work_total"])}</p>')
    page("achievements.html", f"个人成绩 · {AUTHOR}", SOURCE_NOTE, lead + works_overview + metrics
         + section("projects", "产品、研究与运营", project_cards())
         + section("awards", "比赛与荣誉", award_list())
         + section("education", "教育背景", '<div class="prose">' + education + "</div>")
         + f'<p class="note">{escape(SOURCE_NOTE)}</p>')

    lead = subpage("技能与开源", EDITION_NOTE, [("public", "公开版"), ("install", "使用方法"),
                   ("catalog", "工作技能目录"), ("upstream", "上游来源"), ("license", "许可")])
    instructions = '<ol class="instructions"><li>选择下方任一技能，打开说明，即可阅读流程和示例。</li><li>在项目的 <code>.agents/skills/技能名/</code> 中保存相应文件，文件名使用 <code>SKILL.md</code>。也可从仓库直接复制整个技能目录。</li><li>重新打开支持 Agent Skills 的助手，点名技能并附材料。也可以直接把说明当作人工检查表。</li></ol>'
    page("skills.html", f"技能与开源 · {AUTHOR}", EDITION_NOTE, lead + section("public", "五份公开版技能", skill_cards())
         + section("install", "如何使用", instructions)
         + section("catalog", "工作技能目录", catalog(), f'<p>{len(DATA["catalog"])} 项 · 另有 {len(ALIASES)} 个兼容入口</p>')
         + section("upstream", "第三方来源与适配", sources())
         + section("license", "开源许可", f'<div class="prose"><p>{escape(LICENSE_NOTE)}</p><p><a href="./LICENSE" download="LICENSE.txt">下载 MIT 许可原文</a></p></div>'))
    for slug, title, description, role in DATA["editions"]:
        source = f"skills/{slug}/SKILL.md"
        text = (ROOT / source).read_text(encoding="utf-8")
        head = (f'<header class="subpage"><a href="./skills.html">← 全部技能</a><h1>{escape(title)}</h1>'
                f'<p>{escape(description)}</p><div class="actions"><a class="button" href="./{source}" '
                f'download="{slug}.md">下载技能 Markdown ↓</a><span class="tag">{escape(role)} · MIT</span></div></header>')
        page(f"{slug}.html", f"{title} · {AUTHOR}", description,
             head + '<article class="skill-body prose">' + skill_document(text) + '</article>')


def build_markdown():
    works = []
    for w in DATA["works"]:
        works.append(f'- **《{w["title"]}》** · {w["role"]}。{w["responsibilities"]} '
                     f'{w["metric"]} {w["number"]} {w["unit"]}，{w["rank"]}。')
    d = DATA["dashboard"]
    snapshot = (f'筛选条件为「{d["filters"]}」。**播放量 {d["plays"]}**，**累计收藏量 {d["favorites"]}**。'
                f'{d["scope"]}{d["attribution"]}')
    editions = [f'- [{name}](skills/{slug}/SKILL.md)（{role}） · {detail}' for slug, name, detail, role in DATA["editions"]]
    awards = [f'- **{title}** · {detail}' for title, detail in DATA["awards"]]
    projects = [f'- **{title}** · {role}。{detail}' for title, role, detail in DATA["projects"]]
    ach = [f"# {AUTHOR} 的个人成绩", "## 短剧代表作", "\n".join(works), f'两部作品累计播放合计 **{DATA["work_total"]}**。',
           f'## {d["title"]}', snapshot, "## 产品、研究与运营", "\n".join(projects),
           "## 比赛与荣誉", "\n".join(awards), "## 教育背景", "\n".join("- " + v for v in DATA["education"]),
           "## 统计口径", SOURCE_NOTE, f'整理日期 {DATA["updated"]}。']
    write("ACHIEVEMENTS.md", "\n\n".join(ach))
    sk = ["# 秋天技能目录", EDITION_NOTE, "## 可独立使用的 MIT 公开版", "\n".join(editions),
          "## 使用方法", "复制所选的完整技能目录到项目的 `.agents/skills/` 中，或将下载的 Markdown 改名为 `SKILL.md` 放进同名技能目录。重新打开支持 Agent Skills 的助手，点名技能并附上材料。每份技能都带有可人工核对的示例。",
          "## 工作中开发、整合与整理的技能", f'已核对 {len(DATA["catalog"])} 项主要技能。下列版本对应工作资料留存的版本。']
    for group, entries in groups().items():
        sk += [f"### {group}", "\n".join(f"- **{title}**（{relationship}） · `{slug}`。{detail}" for slug, title, detail, relationship in entries)]
    sk += [f"## {len(ALIASES)} 个旧名称兼容入口", "每个旧名称保留原有调用习惯，工作交回对应的编剧、资产、导演或制片岗位。",
           "\n".join(f"- {title} · `{slug}`" for slug, title in ALIASES),
           "## 第三方来源与署名", "\n".join(f'- **{title}** · {detail}' + (f' [上游仓库]({url})' if url else "") for title, detail, url in DATA["upstream"]),
           "## 授权范围", LICENSE_NOTE + " [MIT 许可原文](LICENSE)"]
    write("SKILLS.md", "\n\n".join(sk))
    readme = [f'# {AUTHOR}', f'[![{AUTHOR} 的银杏与场记板插画封面](site/cover.jpg)]({DATA["homepage"]})',
              f'**{DATA["role"]}**。{DATA["intro"]}',
              f'工作联系 · [{DATA["contact_email"]}](mailto:{DATA["contact_email"]})',
              f'[免上传看《这颗算试吃》分镜案例]({WORKBENCH_DEMO}) · 三段原文、六个镜头、两处修订。可以逐镜展开英文提示词，下载当次输入与输出。',
              "华中科技大学动力工程及工程热物理硕士研究生。参与设计「一人剧组」，随团队获 2026 年飞书 AI 先锋未来人才大赛全国总决赛金奖、最佳人气奖、真实落地奖。",
              f'[作品集主页]({DATA["homepage"]}) · [个人成绩](ACHIEVEMENTS.md) · [技能目录与使用方法](SKILLS.md)',
              "## 两部代表作", "\n".join(works), f'两部累计播放合计 **{DATA["work_total"]}**。',
              f'## {d["title"]}', snapshot,
              "## 产品与实践", "\n".join(projects[:3]), "## 可以直接复用的技能", "\n".join(editions),
              "## 维护主页", "本站使用静态 HTML 与 CSS，可直接打开 `index.html` 离线浏览。编辑 `site/portfolio.json`、`site/aliases.json` 或任一公开版技能后，运行 `python3 tools/build.py`，即可同步更新主页和两份 Markdown 清单。",
              "## 开源许可", LICENSE_NOTE + " [MIT 许可原文](LICENSE)"]
    write("README.md", "\n\n".join(readme))


if __name__ == "__main__":
    build_html()
    build_markdown()
