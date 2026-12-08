"""Hand-drawn line-art visuals for the EP Advisory site (all inline SVG, no stock imagery)."""
import random

def _icon(paths):
    return ('<svg class="icon" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths + "</svg>")

ICONS = {
    # industries / case studies (echo the line icons on EP's case study PDFs)
    "truck": _icon('<path d="M4 13h25v18H4z"/><path d="M29 19h8l7 7v5H29"/><circle cx="12" cy="34" r="4"/><circle cx="36" cy="34" r="4"/><path d="M33 23h5"/>'),
    "trees": _icon('<path d="M13 40V30M24 40V27M35 40V31"/><path d="M13 30 7 30 13 10 19 30z"/><path d="M24 27h-7.5L24 5l7.5 22z"/><path d="M35 31h-6l6-17 6 17z"/><path d="M4 40h40"/>'),
    "crane": _icon('<path d="M10 42V8"/><path d="M4 12h36"/><path d="M10 8l6 4M10 8l-6 4"/><path d="M34 12v8"/><path d="M28 20h12v16H28z"/><path d="M28 28h12M34 20v16"/><path d="M4 42h40"/>'),
    "clipboard": _icon('<rect x="11" y="9" width="26" height="33" rx="3"/><path d="M18 9V6h12v3"/><path d="M17 27l5 5 9-11"/>'),
    "scales": _icon('<path d="M24 7v33M15 40h18M10 14h28"/><path d="M10 14 5 25h10z"/><path d="M38 14l-5 11h10z"/><circle cx="24" cy="7" r="1.5"/>'),
    "columns": _icon('<path d="M5 17 24 7l19 10z"/><path d="M11 20v15M19 20v15M29 20v15M37 20v15"/><path d="M6 38h36M4 42h40"/>'),
    "medical": _icon('<path d="M19 6h10v13h13v10H29v13H19V29H6V19h13z"/>'),
    "briefcase": _icon('<rect x="5" y="14" width="38" height="26" rx="3"/><path d="M17 14V9h14v5"/><path d="M5 25h38"/><path d="M22 25v4h4v-4"/>'),
    "sprout": _icon('<path d="M24 42V22"/><path d="M24 26c0-8-6-12-14-12 0 8 6 12 14 12z"/><path d="M24 22c0-7 5-11 13-11 0 7-5 11-13 11z"/><path d="M12 42h24"/>'),
    "steps": _icon('<path d="M6 40h10v-9h10v-9h10v-9h6"/><path d="M36 7h6v6"/><path d="M30 19 42 7"/>'),
    "heart": _icon('<path d="M24 40S7 30 7 18a8.5 8.5 0 0 1 17-3 8.5 8.5 0 0 1 17 3c0 12-17 22-17 22z"/>'),
    "play": _icon('<rect x="5" y="10" width="38" height="28" rx="6"/><path d="M20 18v12l10-6z"/>'),
    # services
    "ledger": _icon('<path d="M9 7h26a4 4 0 0 1 4 4v30H13a4 4 0 0 1-4-4z"/><path d="M9 37a4 4 0 0 1 4-4h26"/><path d="M16 14h16M16 20h16M16 26h10"/>'),
    "report": _icon('<path d="M11 5h18l8 8v30H11z"/><path d="M29 5v8h8"/><path d="M17 36V28M23 36V22M29 36v-5"/>'),
    "compass": _icon('<circle cx="24" cy="24" r="18"/><path d="m31 17-4.5 9.5L17 31l4.5-9.5z"/><circle cx="24" cy="24" r="1.2"/>'),
    "refresh": _icon('<path d="M39 20A16 16 0 0 0 10 15"/><path d="M9 7v8h8"/><path d="M9 28a16 16 0 0 0 29 5"/><path d="M39 41v-8h-8"/>'),
    "lens": _icon('<circle cx="20" cy="20" r="12"/><path d="m29 29 12 12"/><path d="M14 20h12M20 14v12" opacity=".6"/>'),
    "handoff": _icon('<path d="M6 24h12M30 24h12"/><circle cx="24" cy="24" r="6"/><path d="M38 20l4 4-4 4M10 20l-4 4 4 4"/>'),
}

def hero_svg():
    """Tangled lines enter from the left, pass behind the EP mark, and leave as straight ledger lines."""
    rnd = random.Random(11)
    W, H = 640, 560
    mx, my, mw, mh = 330, 120, 236, 300          # monogram box
    n = 11
    out_ys = [my + 22 + i * (mh - 44) / (n - 1) for i in range(n)]
    in_ys = [30 + i * (H - 60) / (n - 1) for i in range(n)]
    rnd.shuffle(in_ys)
    tangled, straight, ticks = [], [], []
    for i, y in enumerate(out_ys):
        y0 = in_ys[i]
        xs = [-10, 90, 190, 270, mx + 12]
        pts = []
        for k, x in enumerate(xs):
            t = k / (len(xs) - 1)
            base = y0 + (y - y0) * (t ** 1.4)
            amp = 110 * (1 - t) ** 0.8
            pts.append((x, base + (rnd.uniform(-amp, amp) if 0 < k < len(xs) - 1 else 0)))
        d = f"M{pts[0][0]} {pts[0][1]:.0f}"
        for k in range(1, len(pts)):
            (x0_, y0_), (x1_, y1_) = pts[k - 1], pts[k]
            dx = (x1_ - x0_) * 0.5
            d += f" C{x0_ + dx:.0f} {y0_:.0f} {x1_ - dx:.0f} {y1_:.0f} {x1_:.0f} {y1_:.0f}"
        tangled.append(f'<path class="tl" style="--d:{i * 0.06:.2f}s" d="{d}" pathLength="1"/>')
        straight.append(f'<path class="sl" style="--d:{0.9 + i * 0.04:.2f}s" d="M{mx + 12} {y:.0f}H{W + 10}" pathLength="1"/>')
        for tx in (600, 628):
            ticks.append(f'<path class="tk" style="--d:{1.4 + i * 0.04:.2f}s" d="M{tx} {y - 5:.0f}v10"/>')
    dots = "".join(f'<circle class="dot" style="--d:{1.0 + i * 0.05:.2f}s" cx="{mx + 12}" cy="{y:.0f}" r="2.4"/>' for i, y in enumerate(out_ys))
    return f"""<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="Tangled lines pass through the EP Advisory mark and come out as straight, orderly ledger lines">
  <g fill="none" stroke-linecap="round">{''.join(tangled)}</g>
    <g fill="none" stroke-linecap="round">{''.join(straight)}{''.join(ticks)}</g>
  <image href="logo-monogram-sage.png" x="{mx}" y="{my}" width="{mw}" height="{mh}" class="mono"/>
  <g>{dots}</g>
</svg>"""

def growth_svg(stage):
    """Line-art plant: 0 sprout, 1 sapling, 2 tree. Drawn on a shared ground line."""
    ground = '<path d="M10 150h180" class="ground"/>'
    if stage == 0:
        art = ('<path d="M100 150v-34"/><path d="M100 124c0-14-10-21-24-21 0 14 10 21 24 21z"/>'
               '<path d="M100 118c0-12 9-19 22-19 0 12-9 19-22 19z"/>')
    elif stage == 1:
        art = ('<path d="M100 150V64"/><path d="M100 118c0-15-11-22-26-22 0 15 11 22 26 22z"/>'
               '<path d="M100 104c0-14 10-21 25-21 0 14-10 21-25 21z"/><path d="M100 86c0-12-9-18-21-18 0 12 9 18 21 18z"/>'
               '<path d="M100 72c0-10 8-16 18-16 0 10-8 16-18 16z"/>')
    else:
        art = ('<path d="M100 150v-44M100 124l-14-12M100 118l13-11"/>'
               '<path d="M66 106a24 24 0 0 1 2-42 32 32 0 0 1 60-6 25 25 0 0 1 16 44 22 22 0 0 1-26 10H86a22 22 0 0 1-20-6z"/>')
    return (f'<svg class="growth" viewBox="0 0 200 160" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ground}{art}</svg>')

def flow_svg():
    """A line that starts tangled and ends clean, with four stops."""
    return ('<svg class="flowline" viewBox="0 0 1000 60" preserveAspectRatio="none" fill="none" aria-hidden="true">'
            '<path d="M0 30c30-26 50 26 80 0s40-24 70 4 30-20 60-8 40 10 70 4 60-2 100 0H1000" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
            '</svg>')
