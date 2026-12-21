# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, intuitive analogies, and active-recall flashcards
for Orthodontics Pro. Zero textbook images or Unicode emojis.
Coverage: Section 3, Chapter 6 (Occlusion - Basic Concepts).
"""

_SVG_OPEN = '<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:\'Plus Jakarta Sans\',sans-serif; background:#0b1329; border-radius:12px;">'


def _svg_ch06_curves_centric():
    return (_SVG_OPEN.format(w=820, h=470) + '''
            <rect width="820" height="470" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">OCCLUSAL CURVES &amp; CENTRIC CONTACT RANGES (OAS p74-76)</text>

            <!-- Panel 1: Curve of Spee -->
            <rect x="24" y="50" width="380" height="200" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="214" y="72" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">1. CURVE OF SPEE (antero-posterior)</text>
            <g fill="#13223e" stroke="#e2e8f0" stroke-width="1.6">
                <rect x="56" y="150" width="22" height="46" rx="6"/>
                <rect x="90" y="156" width="26" height="42" rx="6" transform="rotate(4 103 177)"/>
                <rect x="128" y="160" width="28" height="40" rx="6" transform="rotate(7 142 180)"/>
                <rect x="170" y="158" width="44" height="40" rx="8" transform="rotate(10 192 178)"/>
                <rect x="226" y="148" width="44" height="40" rx="8" transform="rotate(14 248 168)"/>
                <rect x="282" y="132" width="42" height="40" rx="8" transform="rotate(18 303 152)"/>
            </g>
            <path d="M62 150 Q190 188 300 128 Q345 100 370 92" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="6,4"/>
            <circle cx="372" cy="92" r="9" fill="none" stroke="#a78bfa" stroke-width="2"/>
            <text x="372" y="118" fill="#94a3b8" font-size="10" text-anchor="middle">Condyle</text>
            <text x="66" y="214" fill="#94a3b8" font-size="10" text-anchor="middle">Lower canine tip</text>
            <text x="214" y="236" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Arc through cusp tips to condyle; extended = circle of about 4 inch diameter</text>

            <!-- Panel 2: Curve of Wilson -->
            <rect x="416" y="50" width="380" height="200" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="606" y="72" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">2. CURVE OF WILSON (medio-lateral)</text>
            <g fill="#13223e" stroke="#e2e8f0" stroke-width="1.6">
                <path d="M470 200 L478 120 Q500 104 522 118 L530 200 Z" transform="rotate(12 500 160)"/>
                <path d="M682 200 L690 120 Q712 104 734 118 L742 200 Z" transform="rotate(-12 712 160)"/>
            </g>
            <path d="M470 120 Q606 168 742 120" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="6,4"/>
            <text x="500" y="226" fill="#94a3b8" font-size="10" text-anchor="middle">Right lower molar</text>
            <text x="712" y="226" fill="#94a3b8" font-size="10" text-anchor="middle">Left lower molar</text>
            <text x="606" y="112" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Inward (lingual) crown inclination</text>
            <text x="606" y="196" fill="#cbd5e1" font-size="10" text-anchor="middle">Parallel to medial pterygoid pull</text>
            <text x="606" y="212" fill="#cbd5e1" font-size="10" text-anchor="middle">Raised buccal cusps hold food on table</text>

            <!-- Panel 3: Centric contact ranges -->
            <rect x="24" y="262" width="772" height="186" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="410" y="284" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">3. RANGES OF POSTERIOR CENTRIC CONTACTS (stamp cusps)</text>
            <g transform="translate(70,300)">
                <rect x="0" y="0" width="300" height="56" rx="10" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <line x1="0" y1="28" x2="300" y2="28" stroke="#475569" stroke-dasharray="4,3"/>
                <text x="150" y="-4" fill="#94a3b8" font-size="10" text-anchor="middle">Maxillary posterior segment (occlusal view)</text>
                <circle cx="40" cy="28" r="6" fill="#10b981"/><circle cx="110" cy="28" r="6" fill="#10b981"/><circle cx="190" cy="28" r="6" fill="#10b981"/><circle cx="260" cy="28" r="6" fill="#10b981"/>
                <text x="150" y="80" fill="#34d399" font-size="10.5" text-anchor="middle">Facial range: mandibular facial cusp tips on</text>
                <text x="150" y="96" fill="#34d399" font-size="10.5" text-anchor="middle">maxillary central fossae + MESIAL marginal ridges</text>
            </g>
            <g transform="translate(450,300)">
                <rect x="0" y="0" width="300" height="56" rx="10" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <line x1="0" y1="28" x2="300" y2="28" stroke="#475569" stroke-dasharray="4,3"/>
                <text x="150" y="-4" fill="#94a3b8" font-size="10" text-anchor="middle">Mandibular posterior segment (occlusal view)</text>
                <circle cx="40" cy="28" r="6" fill="#f59e0b"/><circle cx="110" cy="28" r="6" fill="#f59e0b"/><circle cx="190" cy="28" r="6" fill="#f59e0b"/><circle cx="260" cy="28" r="6" fill="#f59e0b"/>
                <text x="150" y="80" fill="#fbbf24" font-size="10.5" text-anchor="middle">Lingual range: maxillary lingual cusp tips on</text>
                <text x="150" y="96" fill="#fbbf24" font-size="10.5" text-anchor="middle">mandibular central fossae + DISTAL marginal ridges</text>
            </g>
            <text x="410" y="432" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Anterior teeth: one range, in line with the facial range. Incline contacts: bi-poded (2), tri-poded (3), quadra-poded (4).</text>
        </svg>''')


def _svg_ch06_andrews_keys():
    panels = [
        ("KEY 1", "Molar inter-arch", "U6 MB cusp in lower 6 groove"),
        ("KEY 2", "Crown angulation", "Gingival axis distal to occlusal"),
        ("KEY 3", "Crown inclination", "U incisors +, posteriors -"),
        ("KEY 4", "No rotations", "Rotated molar takes more space"),
        ("KEY 5", "Tight contacts", "No spacing between teeth"),
        ("KEY 6", "Curve of Spee", "Flat, not more than 1.5 mm"),
    ]
    parts = [_SVG_OPEN.format(w=820, h=520), '''
            <rect width="820" height="520" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">ANDREWS' SIX KEYS TO NORMAL OCCLUSION (120 MODELS) &amp; DISCLUSION (OAS p77-80)</text>''']
    for i, (key, name, rule) in enumerate(panels):
        x = 24 + (i % 3) * 260
        y = 50 + (i // 3) * 170
        parts.append(f'''
            <g transform="translate({x},{y})">
                <rect width="248" height="158" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
                <rect width="248" height="28" fill="#4c1d95" rx="8"/>
                <text x="124" y="19" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">{key}: {name.upper()}</text>
                <text x="124" y="146" fill="#cbd5e1" font-size="10.5" text-anchor="middle">{rule}</text>''')
        if i == 0:
            parts.append('''
                <rect x="40" y="44" width="80" height="40" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <rect x="128" y="88" width="90" height="40" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <line x1="172" y1="88" x2="172" y2="128" stroke="#475569" stroke-dasharray="3,3"/>
                <path d="M96 84 L110 98 L124 84" fill="#f59e0b"/>
                <line x1="110" y1="98" x2="172" y2="100" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="4,3"/>
                <text x="80" y="68" fill="#94a3b8" font-size="9.5" text-anchor="middle">Upper 6</text>
                <text x="190" y="116" fill="#94a3b8" font-size="9.5" text-anchor="middle">Lower 6 groove</text>''')
        elif i == 1:
            parts.append('''
                <rect x="94" y="46" width="60" height="80" rx="14" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5" transform="rotate(-10 124 86)"/>
                <line x1="134" y1="40" x2="112" y2="132" stroke="#f59e0b" stroke-width="2"/>
                <text x="40" y="62" fill="#94a3b8" font-size="9.5">Occlusal</text>
                <text x="40" y="126" fill="#94a3b8" font-size="9.5">Gingival (distal)</text>''')
        elif i == 2:
            parts.append('''
                <path d="M50 120 L62 50 Q74 40 84 52 L80 120 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <text x="70" y="134" fill="#34d399" font-size="9.5" text-anchor="middle">U incisor +</text>
                <path d="M160 120 L168 56 Q190 44 212 56 L214 120 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5" transform="rotate(-8 186 88)"/>
                <text x="190" y="134" fill="#fbbf24" font-size="9.5" text-anchor="middle">Posterior -</text>''')
        elif i == 3:
            parts.append('''
                <rect x="40" y="56" width="60" height="50" rx="10" fill="#13223e" stroke="#10b981" stroke-width="1.8"/>
                <text x="70" y="124" fill="#34d399" font-size="9.5" text-anchor="middle">Aligned</text>
                <rect x="150" y="56" width="60" height="50" rx="10" fill="#13223e" stroke="#ef4444" stroke-width="1.8" transform="rotate(25 180 81)"/>
                <text x="180" y="124" fill="#f87171" font-size="9.5" text-anchor="middle">Rotated</text>''')
        elif i == 4:
            parts.append('''
                <rect x="30" y="60" width="44" height="50" rx="10" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <rect x="74" y="60" width="44" height="50" rx="10" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <rect x="118" y="60" width="44" height="50" rx="10" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <rect x="162" y="60" width="44" height="50" rx="10" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
                <circle cx="74" cy="72" r="4" fill="#10b981"/><circle cx="118" cy="72" r="4" fill="#10b981"/><circle cx="162" cy="72" r="4" fill="#10b981"/>''')
        else:
            parts.append('''
                <line x1="30" y1="80" x2="218" y2="80" stroke="#475569" stroke-dasharray="4,3"/>
                <path d="M30 80 Q124 98 218 80" fill="none" stroke="#f59e0b" stroke-width="2.5"/>
                <line x1="124" y1="80" x2="124" y2="89" stroke="#a78bfa" stroke-width="2"/>
                <text x="140" y="112" fill="#c4b5fd" font-size="10">depth up to 1.5 mm</text>''')
        parts.append('''
            </g>''')
    parts.append('''
            <rect x="24" y="394" width="772" height="106" fill="#101a33" stroke="#10b981" stroke-width="1.5" rx="8"/>
            <text x="410" y="416" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">DISCLUSION OF POSTERIOR TEETH</text>
            <text x="220" y="442" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Condylar guidance: condyles slide down eminence</text>
            <text x="220" y="460" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Greatest effect on most distal teeth</text>
            <text x="220" y="478" fill="#f87171" font-size="10.5" text-anchor="middle">Fixed anatomic factor (not controllable)</text>
            <line x1="410" y1="430" x2="410" y2="490" stroke="#1e293b" stroke-width="2"/>
            <text x="600" y="442" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Anterior (incisal) guidance: lower anteriors track</text>
            <text x="600" y="460" fill="#cbd5e1" font-size="10.5" text-anchor="middle">down upper lingual surfaces; affects mesial teeth</text>
            <text x="600" y="478" fill="#34d399" font-size="10.5" text-anchor="middle">Controllable by anterior tooth form and position</text>
        </svg>''')
    return "".join(parts)


def _tooth(x, y, rot=0, dx=0, dy=0, stroke="#e2e8f0"):
    """Simple single-rooted tooth outline at (x, y), optionally tilted and shifted."""
    return (f'<g transform="translate({x + dx},{y + dy}) rotate({rot} 0 40)">'
            f'<path d="M-14 0 Q0 -10 14 0 L12 34 L5 74 Q0 80 -5 74 L-12 34 Z" fill="#13223e" stroke="{stroke}" stroke-width="1.6"/>'
            '</g>')


def _svg_ch07_types():
    cells = [
        ("Normal", 0, 0, 0), ("Distal inclination", 14, 0, 0), ("Mesial inclination", -14, 0, 0),
        ("Lingual incl. (retroclination)", -14, 0, 0), ("Buccal incl. (proclination)", 14, 0, 0),
        ("Bodily displacement", 0, 16, 0), ("Infraversion", 0, 0, 16), ("Supraversion", 0, 0, -14),
    ]
    parts = [_SVG_OPEN.format(w=820, h=520), '''
            <rect width="820" height="520" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">TYPES OF MALOCCLUSION: TOOTH MALPOSITIONS &amp; SAGITTAL SKELETAL PATTERNS (OAS p84-86)</text>
            <rect x="24" y="48" width="772" height="196" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="410" y="68" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">1. INTRA-ARCH: INDIVIDUAL TOOTH MALPOSITIONS (dashed = normal position)</text>
            <line x1="40" y1="96" x2="780" y2="96" stroke="#334155" stroke-dasharray="5,4"/>''']
    for i, (label, rot, dx, dy) in enumerate(cells):
        cx = 72 + i * 93
        parts.append(f'<g opacity="0.35">{_tooth(cx, 100, 0, 0, 0, "#64748b")}</g>')
        stroke = "#e2e8f0" if i == 0 else "#f59e0b"
        parts.append(_tooth(cx, 100, rot, dx, dy, stroke))
        words = label.split(" (")
        parts.append(f'<text x="{cx}" y="206" fill="#cbd5e1" font-size="9.5" text-anchor="middle">{words[0]}</text>')
        if len(words) > 1:
            parts.append(f'<text x="{cx}" y="220" fill="#94a3b8" font-size="9" text-anchor="middle">({words[1]}</text>')
    parts.append('''
            <text x="410" y="238" fill="#94a3b8" font-size="10" text-anchor="middle">Tipping = crown tilts, root stays; bodily = crown and root move together. Also: rotations, transposition, spacing, crowding.</text>
            <rect x="24" y="256" width="772" height="244" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="410" y="276" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">2. SKELETAL: POSSIBLE SAGITTAL JAW RELATIONSHIPS (Fig 3)</text>''')
    combos = [
        ("A Normal|Class I", 0, 0), ("B Bimaxillary|protrusion", 14, 14), ("C Bimaxillary|retrusion", -14, -14),
        ("D Maxillary|prognathism", 14, 0), ("E Mandibular|retrognathism", 0, -14), ("F Max prog +|mand retro", 14, -14),
        ("G Maxillary|retrognathism", -14, 0), ("H Mandibular|prognathism", 0, 14), ("I Max retro +|mand prog", -14, 14),
    ]
    for i, (label, mx, md) in enumerate(combos):
        line1, line2 = label.split("|")
        x = 40 + i * 83
        parts.append(f'''
            <g transform="translate({x},292)">
                <line x1="36" y1="0" x2="36" y2="160" stroke="#334155" stroke-dasharray="3,3"/>
                <rect x="{14 + mx}" y="40" width="44" height="28" rx="6" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.4"/>
                <text x="{36 + mx}" y="58" fill="#fff" font-size="9" text-anchor="middle">MAX</text>
                <rect x="{14 + md}" y="92" width="44" height="28" rx="6" fill="#065f46" stroke="#34d399" stroke-width="1.4"/>
                <text x="{36 + md}" y="110" fill="#fff" font-size="9" text-anchor="middle">MAND</text>
                <text x="36" y="172" fill="#cbd5e1" font-size="9" text-anchor="middle">{line1}</text>
                <text x="36" y="185" fill="#94a3b8" font-size="9" text-anchor="middle">{line2}</text>
            </g>''')
    parts.append('''
            <text x="410" y="490" fill="#94a3b8" font-size="10" text-anchor="middle">Dashed line = normal sagittal position; box to the right = forward (prognathism), to the left = backward (retrognathism).</text>
        </svg>''')
    return "".join(parts)


def _molar_pair(x, y, lower_left, label, verdict, colour):
    """Upper and lower first molars in buccal view, mesial to the left.
    Upper 6 spans 80-200 (MB cusp tip at 110, DB cusp tip at 170).
    Lower 6 spans lower_left to lower_left+100 with its buccal groove at lower_left+35;
    a stub of the lower 7 follows distally where it fits in the panel."""
    groove = lower_left + 35
    l7_start = lower_left + 102
    l7_width = max(0, min(40, 236 - l7_start))
    lower7 = (f'<rect x="{l7_start}" y="110" width="{l7_width}" height="46" rx="6" fill="#064e3b" stroke="#34d399" stroke-width="1.2" stroke-dasharray="3,2"/>'
              f'<text x="{l7_start + l7_width / 2}" y="138" fill="#a7f3d0" font-size="9" text-anchor="middle">7</text>') if l7_width >= 16 else ""
    return f'''
            <g transform="translate({x},{y})">
                <rect width="240" height="220" fill="#101a33" stroke="{colour}" stroke-width="1.5" rx="8"/>
                <text x="120" y="22" fill="{colour}" font-size="12" font-weight="700" text-anchor="middle">{label}</text>
                <text x="16" y="44" fill="#94a3b8" font-size="9">mesial</text>
                <text x="224" y="44" fill="#94a3b8" font-size="9" text-anchor="end">distal</text>
                <path d="M80 54 L200 54 L200 96 Q185 112 170 100 Q155 112 140 98 Q125 112 110 100 Q95 112 80 96 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/>
                <text x="140" y="76" fill="#fff" font-size="10" text-anchor="middle">Upper 6</text>
                <circle cx="110" cy="104" r="4" fill="#f59e0b"/>
                <circle cx="170" cy="104" r="4" fill="#fb7185"/>
                <rect x="{lower_left}" y="110" width="100" height="46" rx="8" fill="#065f46" stroke="#34d399" stroke-width="1.6"/>
                <line x1="{groove}" y1="110" x2="{groove}" y2="138" stroke="#e2e8f0" stroke-width="1.8"/>
                <text x="{lower_left + 66}" y="146" fill="#fff" font-size="10" text-anchor="middle">Lower 6</text>
                {lower7}
                <text x="110" y="176" fill="#fbbf24" font-size="9" text-anchor="middle">MB cusp</text>
                <text x="170" y="176" fill="#fda4af" font-size="9" text-anchor="middle">DB cusp</text>
                <text x="120" y="204" fill="#cbd5e1" font-size="9.5" text-anchor="middle">{verdict}</text>
            </g>'''


def _svg_ch07_angle():
    return (_SVG_OPEN.format(w=820, h=420) + '''
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">ANGLE'S CLASSIFICATION (1899): FIRST PERMANENT MOLAR RELATIONS (OAS p88-93)</text>'''
            + _molar_pair(24, 48, 75, "CLASS I", "Upper MB cusp in lower buccal groove", "#10b981")
            + _molar_pair(290, 48, 135, "CLASS II", "Upper DB cusp in lower buccal groove", "#f59e0b")
            + _molar_pair(556, 48, 9, "CLASS III", "Upper MB cusp between lower 6 and 7", "#ef4444")
            + '''
            <rect x="24" y="282" width="772" height="122" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="214" y="304" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">CLASS II DIVISION 1</text>
            <text x="214" y="326" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Proclined upper incisors, increased overjet</text>
            <text x="214" y="344" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Short hypotonic upper lip, lip trap, low tongue</text>
            <text x="214" y="362" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Hyperactive buccinator and mentalis</text>
            <text x="214" y="380" fill="#fbbf24" font-size="10.5" text-anchor="middle">V-shaped narrow upper arch, deep palate</text>
            <line x1="410" y1="296" x2="410" y2="392" stroke="#1e293b" stroke-width="2"/>
            <text x="604" y="304" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">CLASS II DIVISION 2</text>
            <text x="604" y="326" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Retroclined upper centrals, labially tipped laterals</text>
            <text x="604" y="344" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Deep overbite, decreased overjet, normal lips</text>
            <text x="604" y="362" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Normal muscles, backward path of closure</text>
            <text x="604" y="380" fill="#fbbf24" font-size="10.5" text-anchor="middle">U-shaped square arch, prominent malar process</text>
        </svg>''')


def _svg_ch07_other():
    return (_SVG_OPEN.format(w=820, h=470) + '''
            <rect width="820" height="470" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">SIMON'S PLANES &amp; ACKERMAN-PROFFIT VENN DIAGRAM (OAS p95-98)</text>

            <rect x="24" y="48" width="370" height="400" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="209" y="70" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">SIMON (craniometric)</text>
            <path d="M150 110 Q120 112 112 150 Q106 186 116 214 L104 236 Q112 244 118 246 L116 262 Q122 270 120 282 Q124 306 150 318 Q196 330 236 310 L262 250 L270 170 Q262 110 210 100 Q178 96 150 110 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>
            <circle cx="150" cy="172" r="5" fill="#e2e8f0"/>
            <circle cx="252" cy="196" r="7" fill="none" stroke="#e2e8f0" stroke-width="1.5"/>
            <line x1="60" y1="190" x2="340" y2="190" stroke="#f59e0b" stroke-width="2"/>
            <text x="300" y="184" fill="#fbbf24" font-size="10" text-anchor="middle">FH plane</text>
            <line x1="150" y1="120" x2="150" y2="340" stroke="#10b981" stroke-width="2" stroke-dasharray="6,4"/>
            <text x="150" y="356" fill="#34d399" font-size="10" text-anchor="middle">Orbital plane (under pupil)</text>
            <rect x="140" y="292" width="16" height="22" rx="4" fill="#4c1d95" stroke="#a78bfa"/>
            <text x="196" y="306" fill="#c4b5fd" font-size="9.5">upper canine,</text>
            <text x="196" y="318" fill="#c4b5fd" font-size="9.5">distal third</text>
            <text x="209" y="382" fill="#cbd5e1" font-size="10" text-anchor="middle">FH: attraction (closer) / abstraction (farther)</text>
            <text x="209" y="400" fill="#cbd5e1" font-size="10" text-anchor="middle">Orbital: retraction (closer) / protraction (farther)</text>
            <text x="209" y="418" fill="#cbd5e1" font-size="10" text-anchor="middle">Mid-sagittal: contraction / distraction</text>
            <text x="209" y="436" fill="#94a3b8" font-size="9.5" text-anchor="middle">FH = upper margin of ext. auditory meatus to infra-orbital margin</text>

            <rect x="410" y="48" width="386" height="400" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>
            <text x="603" y="70" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">ACKERMAN-PROFFIT (Venn)</text>
            <ellipse cx="603" cy="248" rx="182" ry="168" fill="none" stroke="#64748b" stroke-width="1.5"/>
            <ellipse cx="610" cy="236" rx="150" ry="140" fill="none" stroke="#94a3b8" stroke-width="1.5"/>
            <circle cx="558" cy="200" r="72" fill="#8b5cf6" fill-opacity="0.12" stroke="#a78bfa" stroke-width="1.6"/>
            <circle cx="660" cy="200" r="72" fill="#f59e0b" fill-opacity="0.10" stroke="#f59e0b" stroke-width="1.6"/>
            <circle cx="609" cy="284" r="72" fill="#10b981" fill-opacity="0.10" stroke="#10b981" stroke-width="1.6"/>
            <text x="530" y="178" fill="#c4b5fd" font-size="10" font-weight="700" text-anchor="middle">Transverse</text>
            <text x="530" y="192" fill="#cbd5e1" font-size="9" text-anchor="middle">buccal / palatal</text>
            <text x="690" y="178" fill="#fbbf24" font-size="10" font-weight="700" text-anchor="middle">Sagittal</text>
            <text x="690" y="192" fill="#cbd5e1" font-size="9" text-anchor="middle">Class I / II / III</text>
            <text x="609" y="318" fill="#34d399" font-size="10" font-weight="700" text-anchor="middle">Vertical</text>
            <text x="609" y="332" fill="#cbd5e1" font-size="9" text-anchor="middle">open / deep / collapsed</text>
            <text x="609" y="236" fill="#f8fafc" font-size="8.5" text-anchor="middle">trans-sagitto-</text>
            <text x="609" y="246" fill="#f8fafc" font-size="8.5" text-anchor="middle">vertical</text>
            <text x="476" y="110" fill="#94a3b8" font-size="9.5" text-anchor="middle">Profile</text>
            <text x="450" y="420" fill="#94a3b8" font-size="9.5">Intra-arch alignment (outer)</text>
            <text x="603" y="440" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Steps: 1 alignment, 2 profile, 3 type, 4 class, 5 bite depth</text>
        </svg>''')


def generate_svg_schematic(ch_id, title=""):
    """Return an original inline SVG schematic by topic ID, or an empty string if unknown."""
    if "occ_ch06_occlusion_terminology_curves_centric" in ch_id:
        return _svg_ch06_curves_centric()
    if "occ_ch06_eccentric_disclusion_andrews_keys" in ch_id:
        return _svg_ch06_andrews_keys()
    if "occ_ch07_types_of_malocclusion" in ch_id:
        return _svg_ch07_types()
    if "occ_ch07_angle_classification" in ch_id:
        return _svg_ch07_angle()
    if "occ_ch07_other_classifications" in ch_id:
        return _svg_ch07_other()
    return ""


LAYMAN_ANALOGIES = {
    "occ_ch06_occlusion_terminology_curves_centric": {
        "title": "Pestle and Mortar Rows",
        "analogy": "Think of the stamp cusps as pestles and the opposing fossae and marginal ridges as mortars: each pestle lands squarely in its mortar so the force goes straight down the root. The curves of Spee and Wilson are like the gentle bowl shape of a mixing dish, tilting every pestle so it pushes in line with the jaw muscles that drive it."
    },
    "occ_ch06_eccentric_disclusion_andrews_keys": {
        "title": "The Ramp and the Six-Point Checklist",
        "analogy": "During side and forward movements the canines and incisors act like a ramp that lifts the back teeth apart, while the condyle sliding down its own slope lifts the far end - the dentist can reshape the front ramp but never the joint slope. Andrews' six keys are the inspection checklist for a finished occlusion: molars keyed, crowns angled and tipped correctly, nothing twisted, no gaps, and a nearly flat occlusal plane."
    },
    "occ_ch07_types_of_malocclusion": {
        "title": "A Bookshelf, Two Shelves and the Wall",
        "analogy": "Picture each arch as a bookshelf. A single book leaning or pushed out of line is an intra-arch problem; two well-built shelves hung out of step with each other is an inter-arch problem; and when the wall brackets themselves are too far forward, back or narrow, the problem is skeletal - which is why one look at the books alone can mislead."
    },
    "occ_ch07_angle_classification": {
        "title": "The Molar as a Fixed Signpost",
        "analogy": "Angle treated the upper first molar like a fixed signpost and asked where the lower molar's buccal groove stood next to it: right under the front cusp (Class I), behind it (Class II), or past it into the gap before the next tooth (Class III). The weakness is that the signpost itself can drift, go missing, or not have arrived yet in a child."
    },
    "occ_ch07_other_classifications": {
        "title": "Three Walls of a Room and a Five-Point Survey",
        "analogy": "Simon measured the arches against three walls of a room - the floor-line Frankfort plane, the front-wall orbital plane and the mid-sagittal partition - and named each arch by whether it sat closer to or farther from each wall. Ackerman and Profitt replaced the single label with a five-point survey: alignment, profile, side-to-side, front-to-back and up-and-down."
    },
}

FLASHCARDS = {
    "occ_ch06_occlusion_terminology_curves_centric": [
        {"q": "Define physiologic occlusion (OAS).", "a": "An occlusion that deviates in one or more ways from ideal yet is well adapted to that particular environment, is esthetic and shows no pathologic manifestations or dysfunction (p73-74)."},
        {"q": "Which cusps are the centric holding (stamp) cusps?", "a": "The facial cusps of mandibular and palatal cusps of maxillary posterior teeth (p74)."},
        {"q": "Curve of Spee: path and size if extended?", "a": "From the lower canine tip along premolar and molar cusp tips as an arc through the condyle; a circle of about 4 inch diameter (p74)."},
        {"q": "Synonyms of centric relation and centric occlusion?", "a": "CR: ligamentous or terminal hinge position. CO: inter-cuspal position or convenience occlusion (p75)."},
        {"q": "Name the poded contacts.", "a": "Bi-poded (2 inclines), tri-poded (3 inclines), quadra-poded (4 inclines) (p76)."}
    ],
    "occ_ch06_eccentric_disclusion_andrews_keys": [
        {"q": "List Andrews' six keys.", "a": "Molar inter-arch relationship, mesio-distal crown angulation, labio-lingual crown inclination, absence of rotation, tight contacts, curve of Spee (p79)."},
        {"q": "Andrews' limit for curve of Spee?", "a": "Flat, not exceeding 1.5 mm (p80)."},
        {"q": "Crown inclination of upper incisors, lower incisors and posteriors?", "a": "Upper incisors positive; lower incisors very mild negative; maxillary and mandibular posteriors negative (p79)."},
        {"q": "Condylar versus incisal guidance - which is controllable?", "a": "Incisal guidance (by modifying anterior tooth form and arrangement); condylar guidance is a fixed anatomic factor (p77)."}
    ],
    "occ_ch07_types_of_malocclusion": [
        {"q": "Three broad types of malocclusion?", "a": "Intra-arch, inter-arch and skeletal (p81)."},
        {"q": "Tipping versus bodily displacement?", "a": "Tipping: crown tilted, root in normal position. Bodily: crown and root moved in the same direction (p84)."},
        {"q": "Retroclination and proclination are which inclinations?", "a": "Retroclination = lingual inclination; proclination = buccal (labial) inclination (p84)."},
        {"q": "Pre-normal versus post-normal occlusion?", "a": "Lower arch more forward (pre-normal) or more distal (post-normal) when biting in centric occlusion (p85)."},
        {"q": "Prognathism versus retrognathism?", "a": "Forward versus backward placement of a jaw in the sagittal plane (p85)."}
    ],
    "occ_ch07_angle_classification": [
        {"q": "Angle's Class II molar relation?", "a": "Disto-buccal cusp of the upper first permanent molar occludes in the buccal groove of the lower first permanent molar (p89)."},
        {"q": "What is lip trap?", "a": "The lower lip cushions the palatal aspect of the upper incisors - Class II division 1 (p89)."},
        {"q": "Class II division 1 versus 2: overjet, arch form, path of closure?", "a": "Div 1: increased, V-shaped narrow, normal. Div 2: decreased, U-shaped square, backward (p93)."},
        {"q": "Causes of pseudo Class III?", "a": "Occlusal prematurities, premature loss of deciduous posteriors, enlarged adenoids (p93)."},
        {"q": "Three drawbacks of Angle's classification?", "a": "Only antero-posterior plane; first molars not fixed points; not usable with missing first molars or in deciduous dentition (also: no skeletal/dental distinction, no etiology, no individual malpositions) (p93-94)."}
    ],
    "occ_ch07_other_classifications": [
        {"q": "Simon's Law of Canine?", "a": "The orbital plane should pass through the distal third of the upper canine (p96)."},
        {"q": "Simon's terms for each plane?", "a": "FH: attraction / abstraction; orbital: retraction / protraction; mid-sagittal: contraction / distraction (p95-96)."},
        {"q": "Dewey Class I type 5?", "a": "Permanent molar drifted mesially due to early extraction of the second deciduous molar or second premolar (p95)."},
        {"q": "Lischer: torsiversion, axiversion, transversion?", "a": "Rotation around the long axis; abnormal axial inclination; transposition of two teeth (p95)."},
        {"q": "Five steps of the Ackerman-Profitt system?", "a": "Alignment, profile, type, class, bite depth (p97-98)."}
    ],
}
