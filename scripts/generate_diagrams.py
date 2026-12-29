"""Rebuild the SVG and Mermaid catalog using the embedded AWS symbols (offline)."""
import html
import json
import re
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "architecture" / "diagrams"


def symbols():
    """Keep the exact vector artwork used by the checked-in diagrams."""
    library = {}
    for file in sorted(FOLDER.glob("*.svg")):
        for key, body in re.findall(r'<symbol id="icon-([\w-]+)"(.*?)</symbol>', file.read_text(encoding="utf-8"), re.DOTALL):
            library[key] = f'<symbol id="icon-{key}"{body}</symbol>'
    return library


def text(x, y, value, size=18, bold=False, color="#232F3E", anchor="middle"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{700 if bold else 400}" fill="{color}">{html.escape(value)}</text>')


def diagram(title, description, height, content, icons, library):
    definitions = "\n".join(library[key] for key in sorted(set(icons)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1280" height="{height}" viewBox="0 0 1280 {height}" font-family="Arial, Helvetica, sans-serif" role="img" aria-labelledby="title desc">
<title id="title">{html.escape(title)}</title>
<desc id="desc">{html.escape(description)}</desc>
<defs>
<marker id="arrow" viewBox="0 0 10 10" markerUnits="userSpaceOnUse" refX="9" refY="5" markerWidth="12" markerHeight="12" orient="auto"><path d="M0 0 L10 5 L0 10 L2.5 5Z" fill="#364A5B"/></marker>
{definitions}
</defs>
<rect width="1280" height="{height}" fill="white"/>
{text(32, 49, title, 32, True, anchor="start")}
{text(1246, 47, PROJECT, 18, True, "#116B9E", "end")}
{chr(10).join(content)}
</svg>
"""


def arrow(route, dashed=False):
    style = ' stroke-dasharray="8 5"' if dashed else ""
    return f'<path d="{route}" fill="none" stroke="#364A5B" stroke-width="2.3"{style} marker-end="url(#arrow)"/>'


def icon(key, x, y, size=60):
    return (f'<use data-service="{key}" xlink:href="#icon-{key}" x="{x-size//2}" '
            f'y="{y-size//2}" width="{size}" height="{size}"/>')


def boundary(x, y, width, height, label, primary=False):
    stroke = "#116B9E" if primary else "#62788A"
    background = "#F2F8FC" if primary else "#FAFBFC"
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{background}" '
            f'stroke="{stroke}" stroke-width="1.6"/>\n'
            + text(x+20, y+33, label, 20, True, stroke, "start"))


def caption(value, length):
    return [line for part in value.split("|") for line in textwrap.wrap(part.strip(), length)]


def write(key, svg, mermaid):
    (FOLDER / f"{key}.svg").write_bytes(svg.encode())
    (FOLDER / f"{key}.mmd").write_bytes(("\n".join(mermaid) + "\n").encode())

PROJECT = "Amazon ECS  /  Reference design"


def main():
    library = symbols()
    for key, spec in json.loads((FOLDER / "source.json").read_bytes()).items():
        nodes = spec["nodes"]
        parts = [boundary(28, 84, 1224, 325, spec["scope"], True)]
        mermaid = ["flowchart LR"]
        step = 1224 // len(nodes)
        xs = [28 + step//2 + i*step for i in range(len(nodes))]
        icons, labels = [], []
        for i, (name, summary, symbol) in enumerate(nodes):
            icons.append(symbol)
            labels.append(name)
            parts.append(icon(symbol, xs[i], 205, 68))
            for j, line in enumerate(caption(name, 20)):
                parts.append(text(xs[i], 277 + 24*j, line, 20, True))
            for j, line in enumerate(caption(summary, 24)):
                parts.append(text(xs[i], 333 + 23*j, line, 17, color="#40586A"))
            detail = html.escape(summary).replace("|", "<br/>")
            mermaid.append(f'    n{i}["{html.escape(name)}<br/>{detail}"]')
        for a, b, optional in spec["edges"]:
            if b == a+1:
                route = f"M{xs[a]+48} 205 H{xs[b]-48}"
            else:
                y = 151 - 18*(b-a-2) - 17*a
                route = f"M{xs[a]+22} 164 V{y} H{xs[b]} V166"
            parts.append(arrow(route, optional))
            connector = "-.->" if optional else "-->"
            mermaid.append(f"    n{a} {connector} n{b}")
        parts.append(text(36, 455, spec["note"], 19, color="#40586A", anchor="start"))
        write(key, diagram(spec["title"], ". ".join(labels), 488, parts, icons, library), mermaid)


if __name__ == "__main__":
    main()
