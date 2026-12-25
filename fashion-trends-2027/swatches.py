"""Draws one SVG fabric pattern per trend."""


def tile(w, h, body, turn=0):
    return w, h, turn, body


def rect(x, y, w, h, fill, o=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" opacity="{o}"/>'


def dot(x, y, r, fill, o=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" opacity="{o}"/>'


def path(d, fill="none", stroke="none", w=1, o=1):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{o}"/>'


def bands(size, *colors, turn=0):
    return tile(size * len(colors), 40, "".join(rect(i * size, 0, size + .5, 40, c) for i, c in enumerate(colors)), turn)


def plaid(size, ground, a, b):
    s = size
    return tile(s, s, rect(0, 0, s, s, ground) + rect(0, 0, s * .4, s, a, .6) + rect(0, 0, s, s * .4, a, .6)
                + rect(s * .68, 0, 3, s, b) + rect(0, s * .68, s, 3, b))


def flower(x, y, r, petal, eye):
    spots = [(0, -1), (.95, -.31), (.59, .81), (-.59, .81), (-.95, -.31)]
    return "".join(dot(x + a * r, y + b * r, r * .72, petal) for a, b in spots) + dot(x, y, r * .5, eye)


def scales(ground, light, dark, s=16):
    return tile(s, s, rect(0, 0, s, s, ground) + "".join(
        dot(x, y, s * .52, dark) + dot(x, y - 1.5, s * .46, ground) + dot(x - 2, y - 3, s * .16, light)
        for x, y in ((0, s), (s, s), (s / 2, s / 2), (0, 0), (s, 0))))


PATTERNS = {
    "Purple": bands(9, "#6f2da8", "#7d3bb6", "#6f2da8", "#642599"),
    "Statement skirts": bands(8, "#d8344a", "#ee5a66", "#b8243b"),
    "Olive and moss green": tile(8, 8, rect(0, 0, 8, 8, "#66702f") + path("M0 8L8 0", stroke="#7f8a40", w=2), 0),
    "Plaid and checks": plaid(44, "#c8322b", "#1e3f33", "#f5cf4f"),
    "Soft tailoring and skirt suits": tile(16, 16, rect(0, 0, 16, 16, "#8b8791") + path("M0 0L8 8L16 0M0 8L8 16L16 8", stroke="#b5b1bb", w=2)),
    "Beading and embellishment": tile(18, 18, rect(0, 0, 18, 18, "#16465a") + dot(5, 5, 3.6, "#f2d9a0") + dot(4, 4, 1.2, "#fff") + dot(14, 14, 3.6, "#e86a92") + dot(13, 13, 1.2, "#fff") + dot(14, 5, 1.6, "#8fd3dd") + dot(5, 14, 1.6, "#8fd3dd")),
    "Bold brights": tile(120, 150, rect(0, 0, 120, 50, "#ff6a13") + rect(0, 50, 120, 50, "#ffd21f") + rect(0, 100, 120, 50, "#1f4fd8")),
    "Blue: ice, aqua, cobalt": tile(120, 144, rect(0, 0, 120, 48, "#d3ecf6") + rect(0, 48, 120, 48, "#85ced1") + rect(0, 96, 120, 48, "#1b46c2")),
    "Satin by day": tile(60, 90, rect(0, 0, 60, 90, "#e9c9b4") + path("M0 20Q30 0 60 20V38Q30 18 0 38Z", "#fbeadf") + path("M0 66Q30 46 60 66V76Q30 56 0 76Z", "#c99c84")),
    "Gold and metallics": tile(30, 30, rect(0, 0, 30, 30, "#c9962b") + path("M15 2L28 15L15 28L2 15Z", "#edc85f") + path("M15 9L21 15L15 21L9 15Z", "#a87516")),
    "Sheer layers": tile(6, 6, rect(0, 0, 6, 6, "#f3e3ea") + path("M0 0H6M0 0V6", stroke="#cda9ba", w=1.2)),
    "Candyfloss pink": tile(34, 34, rect(0, 0, 34, 34, "#ffb3d1") + dot(8, 10, 9, "#ffcbe0", .8) + dot(26, 26, 10, "#ff99c2", .55)),
    "Glossy vinyl and plastic": tile(70, 120, rect(0, 0, 70, 120, "#c31536") + path("M10 0H24L4 120H-10ZM80 0H94L74 120H60Z", "#ff8fa3") + path("M32 0H36L16 120H12Z", "#ffd3da")),
    "Bra tops": tile(24, 20, rect(0, 0, 24, 20, "#2b2024") + path("M0 4Q6 14 12 4Q18 14 24 4", stroke="#e7b9c3", w=2) + dot(12, 15, 1.8, "#e7b9c3")),
    "Clashing prints": tile(60, 60, rect(0, 0, 60, 60, "#ffd94a") + "".join(rect(x, 0, 8, 60, "#e5452f") for x in (0, 16, 32, 48)) + flower(30, 30, 11, "#2456c7", "#fff")),
    "Florals and botanicals": tile(56, 56, rect(0, 0, 56, 56, "#1c2b22") + path("M14 18Q30 34 42 44", stroke="#6f9150", w=2) + flower(14, 16, 8, "#ef7f6d", "#ffd66b") + flower(42, 42, 7, "#f4c8d3", "#c93f5d")),
    "Hip chains and low belts": tile(24, 30, rect(0, 0, 24, 30, "#5b3a2c") + '<ellipse cx="7" cy="12" rx="7" ry="4" fill="none" stroke="#f0c75e" stroke-width="2.4"/><ellipse cx="19" cy="12" rx="7" ry="4" fill="none" stroke="#f0c75e" stroke-width="2.4"/>'),
    "Preppy outdoor": tile(40, 66, rect(0, 0, 40, 66, "#f3ead6") + rect(0, 0, 40, 22, "#1f4d3a") + rect(0, 33, 40, 22, "#b3282d")),
    "Animal print": tile(48, 44, rect(0, 0, 48, 44, "#d99a4e") + "".join(path(f"M{x} {y}q6 -9 13 -2q5 8 -3 12q-9 2 -10 -10", "#a8632a", "#2a170d", 3.4) for x, y in ((3, 13), (26, 32))) + dot(35, 9, 3, "#2a170d") + dot(12, 36, 3, "#2a170d")),
    "Dressy denim": tile(6, 6, rect(0, 0, 6, 6, "#3c6390") + path("M0 6L6 0", stroke="#6d93bd", w=1.4)),
    "Fringe and tassels": tile(9, 40, rect(0, 0, 9, 40, "#7a2f1b") + rect(1, 0, 5, 40, "#c0592f") + rect(2, 0, 1.5, 40, "#e28a5c")),
    "Pastels": bands(24, "#cfe8d5", "#fbeeb0", "#f8cfd8", "#cfdcf5"),
    "Slim cuts": bands(5, "#1d1f2b", "#1d1f2b", "#d9dbe6"),
    "Polished leather": tile(26, 22, rect(0, 0, 26, 22, "#4a2417") + path("M0 6L8 1L15 7L26 4M8 1V-2M15 7L12 16L0 18M12 16L26 20", stroke="#6b3b28", w=1.6)),
    "2010s going-out looks": scales("#d64c9a", "#ffd9ee", "#8d2163"),
    "Cyber grunge": tile(34, 34, rect(0, 0, 34, 34, "#23252b") + path("M17 1L20 14L33 17L20 20L17 33L14 20L1 17L14 14Z", "#aeb6c4")),
    "Long maxi hemlines": bands(14, "#a9b7ad", "#b9c6bc", "#98a79c"),
    "Feathers and birds": tile(26, 24, rect(0, 0, 26, 24, "#7f8c9b") + "".join(path(f"M{x} {y}q-7 -8 0 -18q7 10 0 18", f, "#5d6877", 1) for x, y, f in ((6, 22, "#cfd6de"), (19, 34, "#9fd0c4"), (19, 10, "#9fd0c4")))),
    "One-shoulder and asymmetric": tile(46, 46, rect(0, 0, 46, 46, "#f0e7df") + path("M0 46L46 0V23L23 46ZM0 0H23L0 23Z", "#e2603a")),
    "Culottes": bands(20, "#e6dcc3", "#d5c8a8"),
    "Undone and crumpled": tile(64, 60, rect(0, 0, 64, 60, "#dfe6ea") + path("M0 12L20 22L34 8L64 20L44 34L20 22M44 34L52 60M44 34L10 48L0 40", stroke="#a9b6be", w=2) + path("M20 22L34 8L64 20L44 34Z", "#eef3f5")),
}


def defs(trends):
    missing = set(trends) - set(PATTERNS)
    if missing:
        raise ValueError(f"no swatch drawn for: {sorted(missing)}")
    out = []
    for i, t in enumerate(trends):
        w, h, turn, body = PATTERNS[t]
        spin = f' patternTransform="rotate({turn})"' if turn else ""
        out.append(f'<pattern id="p{i}" width="{w}" height="{h}" patternUnits="userSpaceOnUse"{spin}>{body}</pattern>')
    return "".join(out)
