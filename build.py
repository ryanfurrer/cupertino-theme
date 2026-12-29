#!/usr/bin/env python3
"""Builds themes/*.json from src/. Needs only the Python standard library."""
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

SHARED_DRAWINGS = {"panel-left": ["panel-left", "panel-left-close", "panel-left-open"]}
CONTEXT_SELECTORS = {
    "plus": "[data-chat-composer-form] button svg.lucide-paperclip",
    "chevron-left": '[aria-label="Go back"] svg.lucide-arrow-left',
    "chevron-right": '[aria-label="Go forward"] svg.lucide-arrow-right',
}
VARIANTS = {
    "macos": ("macOS", []),
    "macos-floating": ("macOS Floating", ["floating"]),
}


def read_css(name: str) -> str:
    return (SRC / "css" / f"{name}.css").read_text()


def selector(icon: str) -> str:
    if icon in CONTEXT_SELECTORS:
        return CONTEXT_SELECTORS[icon]
    return ",".join(f"svg.lucide-{name}" for name in SHARED_DRAWINGS.get(icon, [icon]))


def data_uri(path: Path) -> str:
    svg = quote(path.read_text().strip(), safe=" =:/'(),.-")
    return f'url("data:image/svg+xml,{svg}")'


def icon_css() -> str:
    # Context rules come last so they win over the generic ones.
    paths = sorted((SRC / "icons").glob("*.svg"), key=lambda p: (p.stem in CONTEXT_SELECTORS, p.stem))
    all_icons = ",".join(selector(path.stem) for path in paths)
    images = "\n".join(f"{selector(path.stem)} {{ --mac-icon: {data_uri(path)}; }}" for path in paths)
    return f"""/* Original drawings in the style of SF Symbols, whose license rules out embedding the real ones. */
:is({all_icons}) {{
  background: currentColor;
  mask: var(--mac-icon) center / contain no-repeat;
}}
:is({all_icons}) > * {{
  display: none;
}}
{images}
@media (forced-colors: active) {{
  :is({all_icons}) {{ forced-color-adjust: none; background: CanvasText; }}
}}
"""


def main() -> None:
    theme = json.loads((SRC / "theme.json").read_text())
    shared = [read_css("base"), icon_css(), read_css("polish")]
    for theme_id, (name, extras) in VARIANTS.items():
        css = "\n".join([*shared, *map(read_css, extras)])
        output = ROOT / "themes" / f"{theme_id}.json"
        output.write_text(json.dumps({**theme, "name": name, "css": css}, indent=2) + "\n")
        print(f"{output.relative_to(ROOT)}: {len(css)} characters of CSS")


if __name__ == "__main__":
    main()
