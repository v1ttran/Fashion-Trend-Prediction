"""Draws one fashion figure per trend, dressed in that trend's fabric."""

K, W, G, N = "#121113", "#f6f4f1", "#77737a", "#cdbfae"   # black, white, grey, sand
F = "FABRIC"                                             # replaced by the trend's own pattern
SKIN = ["#e9c0a3", "#8a563a", "#f0cfb8", "#5d3826", "#c98f6b"]
HAIR = ["#17120f", "#17120f", "#d8b26e", "#0e0b0a", "#4a2a1b"]

SHAPES = {
    "tank": "M79 91L86 89Q90 108 100 110Q110 108 114 89L121 91Q121 112 129 122Q123 146 119 172H81Q77 146 71 122Q79 112 79 91Z",
    "corset": "M71 117Q86 106 100 119Q114 106 129 117Q123 146 119 170L100 181L81 170Q77 146 71 117Z",
    "bra": "M71 117Q86 104 100 118Q114 104 129 117L127 132Q113 141 100 132Q87 141 73 132Z",
    "tee": "M91 72H109V82Q113 87 134 92Q138 98 131 118Q123 146 119 174H81Q77 146 69 118Q62 98 66 92Q87 87 91 82Z",
    "vee": "M89 82L100 122L111 82Q115 87 134 92Q138 98 131 118Q123 146 119 174H81Q77 146 69 118Q62 98 66 92Q85 87 89 82Z",
    "slant": "M70 119Q96 108 116 87Q126 88 134 92Q138 98 131 118Q123 146 119 172H81Q77 146 70 119Z",
    "blazer": "M89 80L100 136L111 80Q116 86 139 92Q143 106 133 132Q124 156 123 174Q132 200 133 226Q116 231 101 226L100 180L99 226Q84 231 67 226Q68 200 77 174Q76 156 67 132Q57 106 61 92Q84 86 89 80Z",
    "coat": "M88 78L99 150L112 78Q117 86 141 92Q145 108 134 134Q126 160 127 190Q140 290 146 408Q124 416 103 410L100 190L97 410Q76 416 54 408Q60 290 73 190Q74 160 66 134Q55 108 59 92Q83 86 88 78Z",
    "mini": "M81 169H119Q129 190 131 264Q100 270 69 264Q71 190 81 169Z",
    "aline": "M81 169H119Q132 212 149 342Q100 356 51 342Q68 212 81 169Z",
    "bubble": "M81 169H119Q168 196 158 264Q150 288 100 285Q50 288 42 264Q32 196 81 169Z",
    "full": "M81 169H119Q146 232 172 402Q100 424 28 402Q54 232 81 169Z",
    "column": "M81 169H119Q129 200 128 232Q126 380 138 494Q100 502 62 494Q74 380 72 232Q71 200 81 169Z",
    "pencil": "M81 169H119Q130 196 128 232Q125 300 121 352Q100 356 79 352Q75 300 72 232Q70 196 81 169Z",
    "slim": "M81 169H119Q129 195 127 232Q127 290 119 350Q119 410 114 488H102Q102 420 101 350L100 242L99 350Q98 420 98 488H86Q81 410 81 350Q73 290 73 232Q71 195 81 169Z",
    "wide": "M81 169H119Q131 200 139 500H104L100 246L96 500H61Q69 200 81 169Z",
    "culotte": "M81 169H119Q133 230 150 368Q128 374 105 368L100 252L95 368Q72 374 50 368Q67 230 81 169Z",
    "shorts": "M81 169H119Q129 192 130 250H103L100 236L97 250H70Q71 192 81 169Z",
}
ARMS = {
    "down": ("M70 98Q60 138 59 170Q58 206 66 240", "M130 98Q140 138 141 170Q142 206 134 240"),
    "hip": ("M70 98Q52 134 42 160Q56 184 77 197", "M130 98Q140 138 141 170Q142 206 134 240"),
    "both": ("M70 98Q52 134 42 160Q56 184 77 197", "M130 98Q148 134 158 160Q144 184 123 197"),
}
HAIRS = {
    "long": "M83 44Q80 17 100 16Q120 17 117 44L123 128Q113 134 109 100H91Q87 134 77 128Z",
    "wave": "M82 42Q78 14 100 15Q122 14 118 42Q130 62 122 82Q132 104 122 122Q112 118 108 88H92Q88 118 78 122Q68 104 78 82Q70 62 82 42Z",
    "bob": "M82 44Q78 16 100 16Q122 16 118 44L121 74Q110 78 106 66H94Q90 78 79 74Z",
    "bun": "M84 44Q81 19 100 19Q119 19 116 44L108 56H92ZM91 13a9 9 0 1 1 18 0a9 9 0 1 1-18 0Z",
}

# pieces are drawn in order: (shape, fill, opacity)
LOOKS = {
    "Purple": dict(p=[("slim", F), ("tee", F), ("coat", F)], sleeves=F, hair="long", pose="down", glasses=1),
    "Statement skirts": dict(p=[("full", F), ("tank", W)], hair="bun", pose="both", legs=K),
    "Olive and moss green": dict(p=[("column", F), ("tank", F)], hair="wave", pose="hip", belt=K),
    "Plaid and checks": dict(p=[("aline", F), ("blazer", F)], sleeves=F, hair="bob", pose="hip", legs=K, boots=K),
    "Soft tailoring and skirt suits": dict(p=[("pencil", F), ("tank", W), ("blazer", F)], sleeves=F, hair="bun", pose="down", legs=K, glasses=1),
    "Beading and embellishment": dict(p=[("mini", F), ("corset", F)], hair="long", pose="hip", legs=K),
    "Bold brights": dict(p=[("wide", F), ("tee", F)], sleeves=F, hair="bob", pose="both"),
    "Blue: ice, aqua, cobalt": dict(p=[("column", F), ("vee", F)], sleeves=F, hair="long", pose="down"),
    "Satin by day": dict(p=[("column", F), ("tee", G)], sleeves=G, hair="wave", pose="hip"),
    "Gold and metallics": dict(p=[("pencil", F), ("tank", K)], hair="bun", pose="both", legs=K, glasses=1),
    "Sheer layers": dict(p=[("shorts", K), ("bra", K), ("full", F, .62), ("tee", F, .5)], sleeves=F, sheer=1, hair="long", pose="down"),
    "Candyfloss pink": dict(p=[("bubble", F), ("corset", F)], hair="bun", pose="hip"),
    "Glossy vinyl and plastic": dict(p=[("slim", K), ("tee", K), ("coat", F)], sleeves=F, hair="bob", pose="down", glasses=1, belt=K),
    "Bra tops": dict(p=[("wide", K), ("bra", F)], straps=F, hair="long", pose="hip"),
    "Clashing prints": dict(p=[("aline", F), ("blazer", "url(#p{plaid})")], sleeves="url(#p{plaid})", hair="wave", pose="both", legs=K),
    "Florals and botanicals": dict(p=[("full", F), ("tank", F)], hair="wave", pose="down"),
    "Hip chains and low belts": dict(p=[("column", K), ("tank", K)], hair="long", pose="hip", chain=1),
    "Preppy outdoor": dict(p=[("mini", N), ("tee", F)], sleeves=F, hair="bob", pose="down", boots="#5b3a22", collar=W),
    "Animal print": dict(p=[("slim", K), ("tank", K), ("coat", F)], sleeves=F, hair="wave", pose="hip", glasses=1),
    "Dressy denim": dict(p=[("wide", F), ("vee", F)], sleeves=F, hair="long", pose="hip", buttons="#e0b765", belt=K),
    "Fringe and tassels": dict(p=[("mini", F), ("corset", F)], hair="wave", pose="down", fringe="#c0592f", boots=K),
    "Pastels": dict(p=[("aline", F), ("vee", "#fbeeb0")], sleeves="#fbeeb0", hair="bun", pose="hip"),
    "Slim cuts": dict(p=[("slim", F), ("tee", K)], sleeves=K, hair="bob", pose="both"),
    "Polished leather": dict(p=[("pencil", F), ("tee", K), ("blazer", F)], sleeves=F, hair="bun", pose="hip", legs=K, belt=K),
    "2010s going-out looks": dict(p=[("mini", F), ("slant", K)], hair="long", pose="hip", legs=K, bag="#d9b24f"),
    "Cyber grunge": dict(p=[("wide", K), ("tank", F)], hair="bob", pose="down", glasses=1, chain=1, belt=G),
    "Long maxi hemlines": dict(p=[("column", F), ("tank", F)], hair="bun", pose="down"),
    "Feathers and birds": dict(p=[("mini", F), ("corset", K)], hair="long", pose="both", feathers=1, legs=K),
    "One-shoulder and asymmetric": dict(p=[("column", F), ("slant", F)], hair="bun", pose="hip"),
    "Culottes": dict(p=[("culotte", F), ("tee", W)], sleeves=W, hair="bob", pose="hip", belt=K, boots=K),
    "Undone and crumpled": dict(p=[("wide", G), ("tank", W), ("blazer", F)], sleeves=F, hair="wave", pose="down"),
}


def line(d, color, w, o=1, cap="round"):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round" opacity="{o}"/>'


def shape(d, fill, o=1, fold=.75):
    # The gradient on top gives the cloth its light side and shadow side.
    return f'<path d="{d}" fill="{fill}" opacity="{o}"/><path d="{d}" fill="url(#body)" opacity="{fold * o}"/>'


LEG = "M74 214Q71 275 82 348Q79 402 88 478L86 500H96L98 478Q101 402 98 348Q102 290 100 236Z"
LEGS = LEG + " M126 214Q129 275 118 348Q121 402 112 478L114 500H104L102 478Q99 402 102 348Q98 290 100 236Z"
BODY = "M93 58V79Q89 86 69 91Q63 97 70 118Q78 144 82 169Q73 190 73 214L78 240H122L127 214Q127 190 118 169Q122 144 130 118Q137 97 131 91Q111 86 107 79V58Z"
SHOES = "M85 496Q84 512 92 524Q97 520 96 498ZM115 496Q116 512 108 524Q103 520 104 498Z"
BOOTS = "M81 380Q82 440 86 500Q84 514 92 526Q98 520 97 498Q100 440 99 380ZM119 380Q118 440 114 500Q116 514 108 526Q102 520 103 498Q100 440 101 380Z"


def figure(i, name, ids):
    s = LOOKS[name]
    fab = lambda c: c.replace(F, f"url(#p{i})").replace("{plaid}", str(ids["Plaid and checks"]))
    skin, hair = SKIN[i % 5], HAIR[(i * 2 + i // 5) % 5]
    a, b = ARMS[s["pose"]]
    out = [f'<path d="{HAIRS[s["hair"]]}" fill="{hair}"/>', shape(LEGS, s.get("legs", K if s["p"][0][0] in ("wide", "slim") else skin), 1, .5), shape(BODY, skin, 1, .45)]
    out.append(shape(BOOTS, s["boots"], 1, .6) if "boots" in s else f'<path d="{SHOES}" fill="{K}"/>')
    out += [line(a, skin, 9.5), line(b, skin, 9.5)]
    # head: jaw, neck shadow, lids and lips only
    out.append('<path d="M93 66Q100 74 107 66V76Q100 80 93 72Z" fill="#000" opacity=".2"/>'
               f'<path d="M85.5 40Q85 24 100 23Q115 24 114.5 40Q114 56 105 64Q100 68 95 64Q86 56 85.5 40Z" fill="{skin}"/>'
               '<path d="M100 23Q115 24 114.5 40Q114 56 105 64Q100 68 100 66Q105 50 103 40Z" fill="#000" opacity=".07"/>'
               '<path d="M96.5 57Q100 55 103.5 57Q100 60.5 96.5 57Z" fill="#a33f45"/>')
    if s.get("glasses"):
        out.append('<path d="M85.5 38H114.500L113 45Q107 50 102 42H98Q93 50 87 45Z" fill="#0c0b0d"/><path d="M89 40l5 0l-3 4z" fill="#fff" opacity=".35"/>')
    else:
        out.append('<path d="M89 43Q93 45.5 97 43M103 43Q107 45.5 111 43" fill="none" stroke="#1a1210" stroke-width="1.6"/>'
                   f'<path d="M89 37.500Q93 35.5 97 37.500M103 37.500Q107 35.5 111 37.5" fill="none" stroke="{hair}" stroke-width="1.3" opacity=".8"/>')
    out.append(f'<path d="M83.5 48Q80 18 100 18Q120 18 116.5 48Q115 31 100 25Q85 31 83.5 48Z" fill="{hair}"/>')
    # a long coat's sleeves go under its body panels, everything else over
    for piece in s["p"]:
        d, fill, o = SHAPES[piece[0]], fab(piece[1]), piece[2] if len(piece) > 2 else 1
        out.append(shape(d, fill, o))
        if piece[0] in ("blazer", "coat"):
            v = 136 if piece[0] == "blazer" else 150
            out.append(f'<path d="M89 80L80 104L88 108L84 114L100 {v}M111 80L120 104L112 108L116 114L100 {v}" fill="none" stroke="#000" stroke-width="1.3" opacity=".45"/>')
            out.append(f'<path d="M100 {v}V{224 if v == 136 else 408}" stroke="#000" stroke-width="1.2" opacity=".4"/>')
    if "straps" in s:
        out.append(line("M77 116L84 88M123 116L116 88", K, 2.2))
    if "sleeves" in s:
        o, w = (.5, 14) if s.get("sheer") else (1, 16)
        for d in (a, b):
            cut = d.replace("66 240", "64 230").replace("134 240", "136 230").replace("77 197", "70 194").replace("123 197", "130 194")
            out += [line(cut, fab(s["sleeves"]), w, o, "butt"), line(cut, "#000", w, .1 * o, "butt")]
    if "collar" in s:
        out.append(f'<path d="M90 76L100 96L84 92ZM110 76L100 96L116 92Z" fill="{s["collar"]}" stroke="#0003"/>')
    if "buttons" in s:
        out += [f'<circle cx="100" cy="{y}" r="1.8" fill="{s["buttons"]}"/>' for y in (130, 146, 162)]
    if "belt" in s:
        out.append(f'<path d="M80 166Q100 171 120 166V176Q100 181 80 176Z" fill="{s["belt"]}"/><rect x="95" y="168" width="10" height="11" fill="none" stroke="#e3dccf" stroke-width="1.6"/>')
    if "chain" in s:
        for k, dash in ((198, "1 4"), (206, "1 5"), (216, "1 4")):
            out.append(f'<path d="M73 {k}Q100 {k + 22} 127 {k}" fill="none" stroke="#e8bf59" stroke-width="3" stroke-linecap="round" stroke-dasharray="{dash}"/>')
    if "fringe" in s:
        out += [line(f"M{x} {258 + abs(100 - x) * -.05:.0f}Q{x + (x - 100) * .08:.0f} 290 {x + (x - 100) * .12:.0f} {322 + x * 7 % 12}", s["fringe"], 2.2) for x in range(71, 131, 4)]
        out += [line(f"M{x} 168V{196 + x * 5 % 9}", s["fringe"], 2) for x in range(83, 119, 4)]
    if "feathers" in s:
        tones = ("#cfd6de", "#9fd0c4", "#7f8c9b", "#eef1f4")
        for r, y in enumerate((226, 248, 268)):
            out += [f'<ellipse cx="{x}" cy="{y}" rx="6" ry="19" fill="{tones[(x + r) % 4]}" transform="rotate({(100 - x) * .5:.0f} {x} {y})"/>' for x in range(70, 133, 7)]
    if "bag" in s:
        out.append(f'<path d="M136 236L130 262H150L144 236" fill="none" stroke="{s["bag"]}" stroke-width="1.5"/><rect x="124" y="260" width="32" height="20" rx="3" fill="{s["bag"]}"/><rect x="137" y="265" width="6" height="5" fill="{K}"/>')
    return "".join(out)


def symbols(trends):
    if set(trends) != set(LOOKS):
        raise ValueError(f"looks and trends differ: {set(trends) ^ set(LOOKS)}")
    ids = {t: i for i, t in enumerate(trends)}
    return "".join(f'<symbol id="f{i}" viewBox="20 0 160 534">{figure(i, t, ids)}</symbol>' for t, i in ids.items())
