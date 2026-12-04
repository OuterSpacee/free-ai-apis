"""Rebuilds the drawn parts of the README. Run from the repository root after editing the list:

    python scripts/build.py

It writes assets/banner.svg and one thin banner per section (assets/sections/), and refreshes
every API count (banners, contents table, badge). It only changes what is out of date, so
running it twice is safe.
"""
import os
import re

INK, TILE, LINE, TEXT, MUTED, ACCENT = "#0D1117", "#161B22", "#30363D", "#F0F6FC", "#8B949E", "#3FB950"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# 24 x 24 line icons
I = {
    "chat": '<path d="M4 5h16v11H10l-4.5 4v-4H4z"/>',
    "image": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.5"/><path d="M21 16l-5-5-8 8"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "speaker": '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
    "nodes": '<circle cx="6" cy="6" r="2.2"/><circle cx="18" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M8.2 6h7.6M7 8l4 8M17 8l-4 8"/>',
    "eye": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10.5l5-3v9l-5-3z"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    "translate": '<path d="M3 6h10M8 4v2M11 6c-.8 3.6-3.2 6.6-7 8.200M6 9.500c1.200 2.200 3.200 3.900 5.500 4.700"/><path d="M13 20l4-9 4 9M14.500 17h5"/>',
    "document": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "code": '<path d="M9 7l-5 5 5 5M15 7l5 5-5 5"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.6-4.6"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.500-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "layers": '<path d="M12 3l9 4.5-9 4.5-9-4.5zM3 12l9 4.5 9-4.5M3 16.5l9 4.5 9-4.5"/>',
}
SECTION_ICON = {
    "LLM / Text Generation": "chat", "Image Generation": "image", "Speech-to-Text": "mic", "Text-to-Speech": "speaker",
    "Embeddings": "nodes", "Image Recognition / Vision": "eye", "Video Generation": "video",
    "Music / Audio Generation": "music", "Translation": "translate", "Summarization / Extraction": "document",
    "Code Generation": "code", "Search / RAG": "search", "Moderation / Safety": "shield",
    "Model Hosting / Inference": "server", "Multi-Modal Aggregators": "layers",
}
GROUPS = [
    ("Text and code", ["LLM / Text Generation", "Code Generation", "Summarization / Extraction", "Translation", "Embeddings"]),
    ("Images and video", ["Image Generation", "Image Recognition / Vision", "Video Generation"]),
    ("Audio", ["Speech-to-Text", "Text-to-Speech", "Music / Audio Generation"]),
    ("Platforms and safety", ["Search / RAG", "Model Hosting / Inference", "Multi-Modal Aggregators", "Moderation / Safety"]),
]


def anchor(name):
    """The anchor GitHub gives the heading '## name'."""
    return re.sub(r"[^a-z0-9 \-]", "", name.lower()).replace(" ", "-")


def write(path, text):
    if os.path.dirname(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
    old = open(path, encoding="utf-8").read() if os.path.isfile(path) else None
    if old != text:
        open(path, "w", encoding="utf-8", newline="\n").write(text)
        return 1
    return 0


def icon(name, colour, x, y, size, width=1.6):
    return (f'<g transform="translate({x} {y}) scale({size / 24:.4f})" fill="none" stroke="{colour}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round">{I[name]}</g>')


def main_banner(count, sections):
    names = ["chat", "image", "mic", "speaker", "nodes", "eye", "video", "music", "translate", "code", "search", "shield"]
    accent = {"chat", "nodes", "code"}
    W, H, S, GAP = 1280, 320, 64, 16
    x0, y0 = W - 64 - (6 * S + 5 * GAP), (H - (2 * S + GAP)) // 2
    tiles = []
    for i, n in enumerate(names):
        x, y = x0 + (i % 6) * (S + GAP), y0 + (i // 6) * (S + GAP)
        tiles.append(f'  <rect x="{x}" y="{y}" width="{S}" height="{S}" rx="14" fill="{TILE}" stroke="{LINE}"/>\n  '
                     + icon(n, ACCENT if n in accent else TEXT, x + 16, y + 16, 32, 1.6))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Free AI APIs: {count} free APIs in {sections} categories">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="{INK}" stroke="{LINE}"/>
  <g font-family="{FONT}">
    <text x="64" y="112" font-size="15" font-weight="600" letter-spacing="3" fill="{MUTED}">NO CREDIT CARD REQUIRED</text>
    <text x="62" y="178" font-size="62" font-weight="800" letter-spacing="-1.5" fill="{TEXT}"><tspan fill="{ACCENT}">Free</tspan> AI APIs</text>
    <text x="64" y="224" font-size="22" fill="{MUTED}">{count} APIs in {sections} categories</text>
  </g>
{chr(10).join(tiles)}
</svg>
"""


def section_banner(name, count):
    W, H = 720, 60
    noun = "API" if count == 1 else "APIs"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{name}: {count} {noun}">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{INK}" stroke="{LINE}"/>
  <rect x="10" y="10" width="40" height="40" rx="10" fill="{TILE}" stroke="{LINE}"/>
  {icon(SECTION_ICON[name], ACCENT, 19, 19, 22, 1.7)}
  <g font-family="{FONT}">
    <text x="64" y="38" font-size="23" font-weight="700" letter-spacing="-0.3" fill="{TEXT}">{name}</text>
    <text x="{W - 18}" y="36" font-size="13" text-anchor="end" fill="{MUTED}">{count} {noun}</text>
  </g>
</svg>
"""


def main():
    lines = open("README.md", encoding="utf-8").read().split("\n")
    names = [n for _, group in GROUPS for n in group]
    changed = 0

    # section headers become an anchor plus a banner; count the rows of each section
    counts, sec, out = {}, None, []
    for line in lines:
        m = re.match(r'^<img src="assets/sections/[^"]+" alt="([^"]+)"', line)
        if line.startswith("## ") and line[3:].strip() in names:
            sec = line[3:].strip()
            out.append(f'<a name="{anchor(sec)}"></a>')
            out.append(f'<img src="assets/sections/{anchor(sec)}.svg" alt="{sec}" width="100%">')
            continue
        if m:
            sec = m.group(1)
        elif line.startswith("## "):
            sec = None
        if sec and line.startswith("| ["):
            counts[sec] = counts.get(sec, 0) + 1
        out.append(line)
    assert sorted(counts) == sorted(names), sorted(set(names) ^ set(counts))
    text = "\n".join(out)
    total = sum(counts.values())
    shown = f"{total // 10 * 10}+"

    # contents table and the counts in the header
    rows = "\n".join("| **" + g + "** | " + " · ".join(f"[{x}](#{anchor(x)}) `{counts[x]}`" for x in group) + " |"
                     for g, group in GROUPS)
    text, n = re.subn(r"(\| Area \| Categories \|\n\|---\|---\|\n)(?:\| \*\*.*\n)+", lambda m: m.group(1) + rows + "\n", text, count=1)
    assert n == 1, "contents table not found"
    text = re.sub(r"(alt=\"Free AI APIs: )\d+\+", lambda m: m.group(1) + shown, text)
    text = re.sub(r"(badge/APIs-)\d+\+", lambda m: m.group(1) + shown, text)

    changed += write("assets/banner.svg", main_banner(shown, len(names)))
    for name in names:
        changed += write(f"assets/sections/{anchor(name)}.svg", section_banner(name, counts[name]))
    changed += write("README.md", text)
    print(f"{total} APIs in {len(names)} sections; files rewritten: {changed}")


if __name__ == "__main__":
    main()
