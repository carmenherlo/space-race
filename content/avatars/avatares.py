"""Rebuilds avatares.html from colors.yaml and names.yaml.

Run after changing either file:  python content/avatars/avatares.py
"""

from html import escape
from pathlib import Path

import yaml

HERE = Path(__file__).parent
IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
FALLBACK = "#888888"


def load(name: str) -> dict:
    path = HERE / name
    return (yaml.safe_load(path.read_text(encoding="utf-8")) or {}) if path.exists() else {}


def main() -> None:
    colors, names = load("colors.yaml"), load("names.yaml")
    files = sorted(p.name for p in HERE.iterdir() if p.suffix.lower() in IMAGES)
    order = {name: i for i, name in enumerate(colors)}
    files.sort(key=lambda f: (order.get(f, len(order)), f))

    cards, circles = [], []
    for file in files:
        color = colors.get(file)
        ring = color or FALLBACK
        cards.append(
            f'<div class="c" style="border-color:{ring}">'
            f'<div class="img" style="background:{ring}33"><img src="{escape(file)}"></div>'
            f'<div class="sw" style="background:{ring}"></div>'
            f"<b>{escape(str(names.get(file, '—')))}</b>"
            f"<small>{escape(file)}</small>"
            f"<code>{color or 'sin color'}</code></div>"
        )
        circles.append(
            f'<div class="r"><div class="avatar" style="--ring:{ring}">'
            f'<img src="{escape(file)}"></div>'
            f"<b>{escape(str(names.get(file, '—')))}</b>"
            f"<code>{color or 'sin color'}</code></div>"
        )

    html = f"""<!doctype html><meta charset="utf-8"><title>Avatares y colores</title><style>
body{{background:#0b1026;color:#fff;font-family:sans-serif;margin:20px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:18px}}
.c{{border:6px solid;border-radius:14px;padding:10px;display:flex;flex-direction:column;align-items:center;gap:6px;background:#141a3a}}
.img{{width:100%;aspect-ratio:1;border-radius:8px;display:flex}}img{{width:100%;height:100%;object-fit:contain}}
.sw{{width:100%;height:24px;border-radius:6px}}b{{font-size:18px}}small{{opacity:.7}}code{{font-size:16px}}
@media print{{body{{background:#fff;color:#000}}.c{{background:#fff;break-inside:avoid}}*{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}}}
.tabs{{display:flex;gap:8px;margin-bottom:20px}}
.tabs button{{font:inherit;font-size:18px;padding:8px 20px;border-radius:999px;border:2px solid #fff;background:none;color:#fff;cursor:pointer}}
.tabs button.on{{background:#fff;color:#0b1026}}
.view{{display:none}}.view.on{{display:grid}}
.circles{{grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:36px 18px}}
.r{{display:flex;flex-direction:column;align-items:center;gap:8px}}
/* Same as the game's .avatar (app/static/css/base.css): thin white ring, then the colour ring. */
.avatar{{--size:120px;width:var(--size);height:var(--size);border-radius:50%;overflow:hidden;position:relative;
border:calc(var(--size)*.025 + 2px) solid #fff;box-shadow:0 0 0 calc(var(--size)*.05 + 2px) var(--ring),0 6px 16px #0008;margin:12px}}
.avatar img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
@media print{{.tabs{{display:none}}.view{{display:grid!important;margin-bottom:30px}}}}
</style><h1>Avatares y sus colores</h1>
<div class="tabs"><button class="on" data-v="cards">Cartas</button><button data-v="circles">Círculos</button></div>
<div id="cards" class="view g on">{"".join(cards)}</div>
<div id="circles" class="view circles">{"".join(circles)}</div>
<script>
document.querySelectorAll(".tabs button").forEach(b => b.onclick = () => {{
  document.querySelectorAll(".tabs button, .view").forEach(e => e.classList.remove("on"));
  b.classList.add("on"); document.getElementById(b.dataset.v).classList.add("on");
}});
</script>
"""
    (HERE / "avatares.html").write_text(html, encoding="utf-8")
    print(f"avatares.html: {len(files)} avatares")


if __name__ == "__main__":
    main()
