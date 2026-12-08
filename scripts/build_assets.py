#!/usr/bin/env python3
"""Generate the profile README's SVG assets (light + dark variants).

    python3 scripts/build_assets.py

Writes assets/hero-*.svg, assets/card-*.svg and assets/toolkit-*.svg.
Pure standard library; output is deterministic (seeded RNG), so re-running
without edits produces no diff. Edit the CONTENT section below, re-run, commit.

SVGs embedded via <img> cannot load web fonts, so all text uses the same
system font stacks GitHub itself uses. Pills and chips use monospace text so
their widths can be estimated without measuring.
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# ─────────────────────────────── CONTENT ────────────────────────────────

HERO = {
    "kicker": "COMPUTATIONAL NEUROSCIENCE × MACHINE LEARNING",
    "name": "Yuxin Ren",
    "tagline": [
        "Latent-variable models of large-scale neural",
        "recordings, for BCI and closed-loop decoding.",
    ],
    "pills": [("NOW", "MS AIE–BME · Carnegie Mellon"), ("PREV", "BS Neurobio + CS · UC Davis")],
    "caption": "latent dynamics · 9 conditions",
}

# Cards are 400 px wide so two sit side by side on desktop and wrap to one
# column on narrow screens. Keep description lines <= ~46 characters and
# highlight lines <= ~46 characters, or they will run past the card edge.
PROJECTS = [
    {
        "slug": "freezermanager",
        "name": "FreezerManager",
        "tag": "BACKEND",
        "accent": 0.12,
        "desc": ["Self-hostable biospecimen & freezer inventory", "backend for academic and clinical labs."],
        "points": [
            "Append-only, hash-chained audit log",
            "Field-level PHI encryption · RLS-backed RBAC",
            "1,080+ tests under ASan / UBSan / TSan",
        ],
        "lang": ("C++", "#f34b7d"),
        "stack": "gRPC · PostgreSQL · SQLite",
        "live": False,
    },
    {
        "slug": "yuxin-mea",
        "name": "Yuxin_MEA",
        "tag": "PIPELINE",
        "accent": 0.38,
        "desc": ["End-to-end HD-MEA analysis for MaxWell MaxTwo", "recordings, from raw data to network bursts."],
        "points": [
            "Kilosort4 sorting → metric-based auto-curation",
            "ML burst detector: Poisson HMM + HDBSCAN",
            "Plotly plate viewer + multipage Dash app",
        ],
        "lang": ("Python", "#3572A5"),
        "stack": "SpikeInterface · Kilosort4 · Dash",
        "live": False,
    },
    {
        "slug": "labtool",
        "name": "LabTool",
        "tag": "WEB TOOLS",
        "accent": 0.62,
        "desc": ["Zero-dependency browser tools for everyday", "wet-lab math. Your data never leaves the page."],
        "points": [
            "BCA assay, qPCR analysis, RT & seeding calcs",
            "Plate layout planner, 6 to 1536 wells",
            "Reads raw instrument output directly",
        ],
        "lang": ("JavaScript", "#f1e05a"),
        "stack": "HTML · CSS · no build step",
        "live": True,
    },
    {
        "slug": "jj-tutorial",
        "name": "jj-tutorial",
        "tag": "TUTORIAL",
        "accent": 0.84,
        "desc": ["Learn the Jujutsu VCS interactively, in", "English and 简体中文."],
        "points": [
            "A simulated jj that runs in the browser",
            "Animated commit graph, side by side with Git",
            "Live-checked challenges · golden tests vs jj",
        ],
        "lang": ("TypeScript", "#3178c6"),
        "stack": "Astro · Starlight · Preact",
        "live": True,
    },
]

TOOLKIT = [
    {
        "slug": "code",
        "groups": [
            ("LANGUAGES", [
                ("Python", "#3776AB"), ("C", "#A8B9CC"), ("C++", "#00599C"), ("R", "#276DC3"),
                ("MATLAB", "#E16737"), ("Go", "#00ADD8"), ("Java", "#ED8B00"),
                ("SystemVerilog", "#4A4E69"),
            ]),
            ("ML & DATA", [
                ("PyTorch", "#EE4C2C"), ("TensorFlow", "#FF6F00"), ("NumPy", "#4DABCF"),
                ("SciPy", "#8CAAE6"), ("scikit-learn", "#F7931E"), ("Pandas", "#E70488"),
                ("Matplotlib", "#11557C"), ("Seaborn", "#4C72B0"), ("Plotly", "#3F4F75"),
                ("SpikeInterface", "#6A5ACD"),
            ]),
        ],
    },
    {
        "slug": "lab",
        "groups": [
            ("TOOLS & DEVOPS", [
                ("Git", "#F05032"), ("Linux", "#FCC624"), ("Ubuntu", "#E95420"), ("CMake", "#064F8C"),
                ("Make", "#A42E2B"), ("SQLite", "#003B57"), ("Fiji", "#00B4A0"), ("LaTeX", "#008080"),
            ]),
            ("WET LAB", [
                ("Primary neuron culture", "#2E8B57"), ("IHC / ICC", "#6A3FA0"),
                ("Cryosectioning", "#5B7A99"), ("Confocal imaging", "#00A5A5"),
                ("Rodent surgery", "#B5433F"), ("qPCR", "#D97706"),
            ]),
        ],
    },
]

# ─────────────────────────────── THEME ──────────────────────────────────

THEMES = {
    "light": {
        "bg": "#f6f8fa", "border": "#d0d7de", "fg": "#1f2328", "muted": "#59636e",
        "faint": "#8c959f", "grid": "#d8dee4", "link": "#0969da", "chip": "#ffffff",
        # matplotlib "plasma", trimmed so the yellow end stays readable on white
        "ramp": (0.0, 0.82),
    },
    "dark": {
        "bg": "#151b23", "border": "#3d444d", "fg": "#f0f6fc", "muted": "#9198a1",
        "faint": "#656c76", "grid": "#262c36", "link": "#4493f8", "chip": "#0d1117",
        "ramp": (0.22, 1.0),
    },
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
MONO_EM = 0.61
GUTTER = 3  # transparent margin around each card, px (gives ~10 px between cards)  # average monospace advance, in em (SF Mono / Menlo ≈ 0.60, Consolas ≈ 0.55)

PLASMA = ["#0d0887", "#5302a3", "#8b0aa5", "#b83289", "#db5c68", "#f48849", "#febd2a", "#f0f921"]


# ─────────────────────────────── COLOR ──────────────────────────────────

def _rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))  # type: ignore[return-value]


def _hex(c) -> str:
    return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02x}" for v in c)


def _mix(a: str, b: str, t: float) -> str:
    ca, cb = _rgb(a), _rgb(b)
    return _hex(tuple(x + (y - x) * t for x, y in zip(ca, cb)))


def _lum(h: str) -> float:
    def ch(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in _rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def legible(color: str, bg: str, target: float) -> str:
    """Nudge a brand color toward black/white until it reads against bg."""
    toward = "#ffffff" if _lum(bg) < 0.2 else "#000000"
    t = 0.0
    out = color
    while contrast(out, bg) < target and t < 1:
        t += 0.04
        out = _mix(color, toward, t)
    return out


def plasma(x: float) -> str:
    x = max(0.0, min(1.0, x)) * (len(PLASMA) - 1)
    i = min(int(x), len(PLASMA) - 2)
    return _mix(PLASMA[i], PLASMA[i + 1], x - i)


def ramp(theme: dict, x: float) -> str:
    lo, hi = theme["ramp"]
    return plasma(lo + (hi - lo) * x)


# ─────────────────────────────── SVG ────────────────────────────────────

def svg_open(w: int, h: int, label: str, css: str, margin: int = 0) -> str:
    m = margin
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 2 * m}" height="{h + 2 * m}" viewBox="{-m} {-m} {w + 2 * m} {h + 2 * m}" '
        f'role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">\n'
        f"<title>{escape(label)}</title>\n<style>\n{css}\n</style>\n"
    )


def base_css(t: dict) -> str:
    return (
        f"text{{font-family:{SANS}}}\n"
        f".mono{{font-family:{MONO}}}\n"
        f".fg{{fill:{t['fg']}}} .muted{{fill:{t['muted']}}} .faint{{fill:{t['faint']}}} .link{{fill:{t['link']}}}\n"
    )


def mono_w(text: str, size: float, spacing: float = 0.0) -> float:
    return len(text) * (size * MONO_EM + spacing)


# ─────────────────────────────── HERO ───────────────────────────────────

def trajectories(rng: random.Random, k: int = 9, steps: int = 140):
    """Rotational latent trajectories, à la jPCA plots of motor cortex."""
    out = []
    for i in range(k):
        u = i / (k - 1)
        theta0 = 2.35 + 1.05 * u + rng.uniform(-0.05, 0.05)
        r0 = 0.58 + 0.42 * u + rng.uniform(-0.03, 0.03)
        sweep = 4.0 + 0.5 * u
        decay = 0.42
        wob_a, wob_p = rng.uniform(0.04, 0.08), rng.uniform(0, math.tau)
        pts = []
        for s in range(steps + 1):
            f = s / steps
            th = theta0 + sweep * f
            r = r0 * math.exp(-decay * f) * (1 + wob_a * math.sin(2.6 * th + wob_p))
            pts.append((r * math.cos(th) + 0.06 * f, r * math.sin(th) * 0.78))
        out.append((u, pts))
    return out


def spikes(rng: random.Random, units: int, width: float, bursts):
    """Poisson baseline plus synchronous network bursts (HD-MEA style)."""
    rows = []
    for _ in range(units):
        ts = [rng.uniform(0, width) for _ in range(rng.randint(5, 13))]
        for c in bursts:
            n = max(1, int(rng.gauss(5.5, 1.6)))
            ts += [rng.gauss(c * width, 0.011 * width) for _ in range(n)]
        rows.append(sorted(t for t in ts if 0 <= t <= width))
    return rows


def hero(t: dict) -> str:
    W, H = 1200, 400
    rng = random.Random(20261207)
    accent = legible(ramp(t, 0.42), t["bg"], 4.5)
    accent2 = legible(ramp(t, 0.72), t["bg"], 3.0)
    sweep_s = 9.0

    css = base_css(t) + f"""
.kick{{font-size:14px;letter-spacing:2.4px;fill:{accent}}}
.name{{font-size:76px;font-weight:650;letter-spacing:-1.6px;fill:{t['fg']}}}
.tag{{font-size:23px;fill:{t['muted']}}}
.pill{{font-size:14px}}
.cap{{font-size:12px;fill:{t['faint']}}}
.tr{{fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;
  animation:draw 2.1s cubic-bezier(.3,.6,.2,1) both}}
.end{{animation:pop .5s ease-out both}}
.tk{{fill:{t['faint']};animation:flash {sweep_s}s linear infinite both}}
.ph{{animation:sweep {sweep_s}s linear infinite}}
@keyframes draw{{from{{stroke-dasharray:1 1;stroke-dashoffset:1}}to{{stroke-dasharray:1 1;stroke-dashoffset:0}}}}
@keyframes pop{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes flash{{0%{{fill:{t['faint']}}}1%{{fill:{accent2}}}9%{{fill:{t['faint']}}}100%{{fill:{t['faint']}}}}}
@keyframes sweep{{from{{transform:translateX(0)}}to{{transform:translateX(1080px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.ph{{display:none}}}}"""

    label = f"{HERO['name']}: {' '.join(HERO['tagline'])}"
    o = [svg_open(W, H, label, css)]
    o.append(
        f'<defs><linearGradient id="trail" x1="0" x2="1">'
        f'<stop offset="0" stop-color="{accent2}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{accent2}" stop-opacity=".14"/></linearGradient></defs>\n'
    )
    o.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{t["bg"]}" stroke="{t["border"]}"/>\n')

    # ── text column
    x0 = 60
    o.append(f'<text class="mono kick" x="{x0}" y="92">{escape(HERO["kicker"])}</text>\n')
    o.append(f'<text class="name" x="{x0 - 3}" y="170">{escape(HERO["name"])}</text>\n')
    for i, line in enumerate(HERO["tagline"]):
        o.append(f'<text class="tag" x="{x0}" y="{216 + i * 31}">{escape(line)}</text>\n')

    px, py, ph = x0, 274, 34
    for j, (lead, body) in enumerate(HERO["pills"]):
        full = f"{lead}  {body}"
        w = mono_w(full, 14) + 34
        stroke = accent if j == 0 else t["border"]
        o.append(f'<rect x="{px}" y="{py}" width="{w:.1f}" height="{ph}" rx="{ph/2}" fill="{t["chip"]}" stroke="{stroke}"/>\n')
        lead_fill = accent if j == 0 else t["faint"]
        o.append(
            f'<text class="mono pill" x="{px + w/2:.1f}" y="{py + 22}" text-anchor="middle">'
            f'<tspan fill="{lead_fill}" font-weight="600">{lead}</tspan>'
            f'<tspan class="fg" xml:space="preserve">  {escape(body)}</tspan></text>\n'
        )
        px += w + 12

    # ── latent trajectory figure (auto-fit into the right-hand box)
    fx0, fx1, fy0, fy1 = 740, 1140, 48, 300
    o.append(f'<text class="mono cap" x="{fx1}" y="{fy0 + 6}" text-anchor="end">{escape(HERO["caption"])}</text>\n')
    ax, ay = fx0 + 8, fy1 - 4
    o.append(
        f'<path d="M{ax} {ay - 54}V{ay}H{ax + 54}" fill="none" stroke="{t["faint"]}" stroke-width="1.2"/>\n'
        f'<text class="mono cap" x="{ax + 60}" y="{ay + 4}">z₁</text>\n'
        f'<text class="mono cap" x="{ax - 4}" y="{ay - 62}">z₂</text>\n'
    )
    trs = trajectories(rng)
    xs_all = [x for _, pts in trs for x, _ in pts]
    ys_all = [y for _, pts in trs for _, y in pts]
    bx0, bx1, by0, by1 = fx0 + 44, fx1 - 6, fy0 + 26, fy1 - 14
    k = min((bx1 - bx0) / (max(xs_all) - min(xs_all)), (by1 - by0) / (max(ys_all) - min(ys_all)))
    cx = (bx0 + bx1) / 2 - k * (max(xs_all) + min(xs_all)) / 2
    cy = (by0 + by1) / 2 + k * (max(ys_all) + min(ys_all)) / 2
    sx = sy = k
    for i, (u, pts) in enumerate(trs):
        col = ramp(t, u)
        d = "M" + " L".join(f"{cx + x * sx:.1f} {cy - y * sy:.1f}" for x, y in pts)
        delay = 0.25 + i * 0.11
        o.append(f'<path class="tr" d="{d}" stroke="{col}" pathLength="1" style="animation-delay:{delay:.2f}s"/>\n')
        (xs, ys), (xe, ye) = pts[0], pts[-1]
        o.append(f'<circle cx="{cx + xs * sx:.1f}" cy="{cy - ys * sy:.1f}" r="3" fill="{t["bg"]}" stroke="{col}" stroke-width="1.6"/>\n')
        o.append(
            f'<circle class="end" cx="{cx + xe * sx:.1f}" cy="{cy - ye * sy:.1f}" r="4.2" fill="{col}" '
            f'style="animation-delay:{delay + 1.9:.2f}s"/>\n'
        )

    # ── spike raster band with a sweeping playhead
    rx0, rw, ry0, units, row_h = 60, 1080, 320, 12, 4.6
    o.append(f'<line x1="{rx0}" x2="{rx0 + rw}" y1="{ry0 - 12}" y2="{ry0 - 12}" stroke="{t["grid"]}"/>\n')
    for r, ts in enumerate(spikes(rng, units, rw, (0.17, 0.49, 0.83))):
        y = ry0 + r * row_h
        for s in ts:
            o.append(
                f'<rect class="tk" x="{rx0 + s:.1f}" y="{y:.1f}" width="2" height="3.6" '
                f'style="animation-delay:{s / rw * sweep_s:.2f}s"/>\n'
            )
    o.append(
        f'<g class="ph"><rect x="{rx0 - 72}" y="{ry0 - 6}" width="72" height="{units * row_h + 10}" fill="url(#trail)"/>'
        f'<line x1="{rx0}" x2="{rx0}" y1="{ry0 - 6}" y2="{ry0 + units * row_h + 4}" stroke="{accent2}" stroke-width="1.5"/></g>\n'
    )
    o.append("</svg>\n")
    return "".join(o)


# ─────────────────────────────── CARDS ──────────────────────────────────

def card(p: dict, t: dict) -> str:
    W, H = 400, 226
    accent = legible(ramp(t, p["accent"]), t["bg"], 3.0)
    accent_txt = legible(accent, t["bg"], 4.5)
    css = base_css(t) + """
.name{font-size:18px;font-weight:600}
.tag{font-size:11px;letter-spacing:1.4px}
.desc{font-size:14px}
.pt{font-size:13px}
.ft{font-size:12px}"""
    label = f"{p['name']}: {' '.join(p['desc'])} " + " ".join(f"{s}." for s in p["points"])
    o = [svg_open(W, H, label, css, GUTTER)]
    o.append(f'<defs><clipPath id="c"><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12"/></clipPath></defs>\n')
    o.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["bg"]}"/>\n')
    o.append(f'<rect x="0" y="0" width="{W}" height="3" fill="{accent}" clip-path="url(#c)"/>\n')
    o.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{t["border"]}"/>\n')

    x = 24
    o.append(f'<text class="name link" x="{x}" y="42">{escape(p["name"])}</text>\n')
    o.append(f'<text class="mono tag" x="{W - x}" y="41" text-anchor="end" fill="{accent_txt}">{escape(p["tag"])}</text>\n')
    for i, line in enumerate(p["desc"]):
        o.append(f'<text class="desc muted" x="{x}" y="{70 + i * 20}">{escape(line)}</text>\n')
    for i, line in enumerate(p["points"]):
        y = 124 + i * 21
        o.append(f'<rect x="{x}" y="{y - 8}" width="6" height="6" rx="1.5" fill="{accent}"/>\n')
        o.append(f'<text class="pt fg" x="{x + 16}" y="{y}">{escape(line)}</text>\n')

    fy = H - 20
    o.append(f'<line x1="{x}" x2="{W - x}" y1="{fy - 22}" y2="{fy - 22}" stroke="{t["grid"]}"/>\n')
    lang, lcol = p["lang"]
    o.append(f'<circle cx="{x + 6}" cy="{fy - 4}" r="6" fill="{lcol}"/>\n')
    o.append(f'<text class="ft muted" x="{x + 18}" y="{fy}">{escape(lang)}<tspan class="faint" xml:space="preserve">  ·  {escape(p["stack"])}</tspan></text>\n')
    if p["live"]:
        o.append(f'<text class="ft link" x="{W - x}" y="{fy}" text-anchor="end">live demo ↗</text>\n')
    o.append("</svg>\n")
    return "".join(o)


def toolkit_layout(groups, inner_w: float):
    """Flow chips into rows; return [(label, y_label, [(x, y, w, name, color)])], height."""
    size, pad_l, pad_r, ch, gap_x, gap_y = 12, 24, 11, 26, 7, 8
    laid, y = [], 26
    for label, items in groups:
        y_label = y + 10
        y += 22
        x, row = 0.0, []
        for name, color in items:
            w = pad_l + mono_w(name, size) + pad_r
            if x and x + w > inner_w:
                x, y = 0.0, y + ch + gap_y
            row.append((x, y, w, name, color))
            x += w + gap_x
        laid.append((label, y_label, row))
        y += ch + 24
    return laid, y - 24 + 22


def toolkit(c: dict, t: dict, height: float) -> str:
    W = 400
    H = int(math.ceil(height))
    css = base_css(t) + """
.lbl{font-size:11px;letter-spacing:1.4px}
.chip{font-size:12px}"""
    label = "; ".join(f"{g.title()}: {', '.join(n for n, _ in items)}" for g, items in c["groups"])
    o = [svg_open(W, H, label, css, GUTTER)]
    o.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>\n')
    x0 = 24
    laid, _ = toolkit_layout(c["groups"], W - 2 * x0)
    for label_txt, y_label, row in laid:
        o.append(f'<text class="mono lbl faint" x="{x0}" y="{y_label}">{escape(label_txt)}</text>\n')
        for x, y, w, name, color in row:
            dot = legible(color, t["chip"], 3.0)
            o.append(f'<rect x="{x0 + x:.1f}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{t["chip"]}" stroke="{t["border"]}"/>\n')
            o.append(f'<circle cx="{x0 + x + 13:.1f}" cy="{y + 13}" r="4" fill="{dot}"/>\n')
            o.append(f'<text class="mono chip fg" x="{x0 + x + 24:.1f}" y="{y + 17.5}">{escape(name)}</text>\n')
    o.append("</svg>\n")
    return "".join(o)


# ─────────────────────────────── MAIN ───────────────────────────────────

def main() -> None:
    OUT.mkdir(exist_ok=True)
    written = []

    def put(name: str, svg: str) -> None:
        (OUT / name).write_text(svg, encoding="utf-8")
        written.append(name)

    tk_h = max(toolkit_layout(c["groups"], 400 - 48)[1] for c in TOOLKIT)
    for mode, t in THEMES.items():
        put(f"hero-{mode}.svg", hero(t))
        for p in PROJECTS:
            put(f"card-{p['slug']}-{mode}.svg", card(p, t))
        for c in TOOLKIT:
            put(f"toolkit-{c['slug']}-{mode}.svg", toolkit(c, t, tk_h))
    for n in written:
        print(f"assets/{n}  {(OUT / n).stat().st_size / 1024:5.1f} KB")


if __name__ == "__main__":
    main()
