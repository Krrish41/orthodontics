# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, intuitive analogies, and active-recall flashcards
for Orthodontics. Zero textbook images or Unicode emojis.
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
                <text x="195" y="107" fill="#94a3b8" font-size="9.5" text-anchor="middle">Lower 6</text><text x="195" y="120" fill="#94a3b8" font-size="9.5" text-anchor="middle">groove</text>''')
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
            <text x="251" y="306" fill="#c4b5fd" font-size="9.5">upper canine,</text>
            <text x="251" y="318" fill="#c4b5fd" font-size="9.5">distal third</text>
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
            <text stroke="#313c4b" stroke-width="4" paint-order="stroke" x="609" y="236" fill="#f8fafc" font-size="8.5" text-anchor="middle">trans-sagitto-</text>
            <text stroke="#1e3151" stroke-width="4" paint-order="stroke" x="609" y="246" fill="#f8fafc" font-size="8.5" text-anchor="middle">vertical</text>
            <text x="476" y="110" fill="#94a3b8" font-size="9.5" text-anchor="middle">Profile</text>
            <text x="450" y="420" fill="#94a3b8" font-size="9.5">Intra-arch alignment (outer)</text>
            <text x="603" y="440" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Steps: 1 alignment, 2 profile, 3 type, 4 class, 5 bite depth</text>
        </svg>''')


def _panel(x, y, w, h, title):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>'
            f'<text x="{x + w / 2}" y="{y + 22}" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">{title}</text>')


def _lines(x, y, rows, colour="#cbd5e1", size=10.5, step=17, anchor="start"):
    return "".join(f'<text x="{x}" y="{y + i * step}" fill="{colour}" font-size="{size}" text-anchor="{anchor}">{r}</text>'
                   for i, r in enumerate(rows))


def _svg_ch11_aids():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">ORTHODONTIC DIAGNOSTIC AIDS &amp; CASE HISTORY (OAS p133-139)</text>',
             '<rect x="300" y="48" width="220" height="34" rx="8" fill="#4c1d95" stroke="#a78bfa"/>',
             '<text x="410" y="70" fill="#f8fafc" font-size="12" font-weight="700" text-anchor="middle">Diagnostic aids</text>',
             '<path d="M410 82 L410 96 L210 96 L210 108 M410 96 L610 96 L610 108" fill="none" stroke="#a78bfa" stroke-width="1.6"/>',
             _panel(24, 108, 372, 190, "ESSENTIAL (all cases, simple)"),
             _lines(44, 156, ["1. Case history", "2. Clinical examination", "3. Study models",
                              "4. Radiographs: periapical, bite wing, panoramic", "5. Facial photographs"]),
             _panel(424, 108, 372, 190, "SUPPLEMENTAL (selected cases)"),
             _lines(444, 152, ["1. Ceph, occlusal, lateral jaw, cone shift films", "2. Electromyography",
                               "3. Hand-wrist radiographs (bone age)", "4. Endocrine tests", "5. Basal metabolic rate",
                               "6. Diagnostic setup", "7. Occlusograms"], size=10, step=16),
             _panel(24, 312, 772, 140, "CASE HISTORY SEQUENCE, THEN GENERAL EXAMINATION")]
    steps = ["Personal", "Chief", "Medical", "Dental", "Pre-natal", "Post-natal", "Family", "General"]
    subs = ["name, age, sex", "own words", "aspirin, epilepsy", "eruption, trauma", "forceps, drugs", "feeding, habits", "Class II/III, cleft", "gait, build"]
    for i, (s, t) in enumerate(zip(steps, subs)):
        x = 40 + i * 94
        parts.append(f'<rect x="{x}" y="352" width="84" height="40" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.2"/>')
        parts.append(f'<text x="{x + 42}" y="376" fill="#f8fafc" font-size="10.5" font-weight="700" text-anchor="middle">{s}</text>')
        parts.append(f'<text x="{x + 42}" y="410" fill="#94a3b8" font-size="9" text-anchor="middle">{t}</text>')
        if i < 7:
            parts.append(f'<path d="M{x + 84} 372 L{x + 94} 372" stroke="#f59e0b" stroke-width="2"/>')
    parts.append('<text x="410" y="438" fill="#fbbf24" font-size="10" text-anchor="middle">Body build: Aesthetic (narrow arches), Pletoric (large square), Athletic (normal); Sheldon: ecto-, meso-, endomorphic</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch11_profile():
    return (_SVG_OPEN.format(w=820, h=470) + '''
            <rect width="820" height="470" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">PROFILE LINES, FACIAL THIRDS &amp; NASOLABIAL ANGLE (OAS p140-144)</text>''' +
            _panel(24, 48, 500, 404, "SOFT TISSUE PROFILE") + '''
            <path d="M250 80 Q300 84 312 140 Q318 176 322 196 L352 236 L326 246 Q334 262 330 276 Q340 290 330 306 Q326 330 316 340 Q320 372 296 392 Q260 410 230 404" fill="none" stroke="#e2e8f0" stroke-width="2"/>
            <circle cx="314" cy="150" r="4" fill="#e2e8f0"/><text x="300" y="146" fill="#94a3b8" font-size="9.5" text-anchor="end">Forehead</text>
            <circle cx="326" cy="266" r="4" fill="#f59e0b"/><text x="350" y="270" fill="#fbbf24" font-size="9.5">Soft tissue A</text>
            <circle cx="318" cy="370" r="4" fill="#f59e0b"/><text x="340" y="374" fill="#fbbf24" font-size="9.5">Soft tissue pogonion</text>
            <line x1="314" y1="150" x2="326" y2="266" stroke="#10b981" stroke-width="2"/>
            <line x1="326" y1="266" x2="318" y2="370" stroke="#10b981" stroke-width="2"/>
            <text x="140" y="300" fill="#34d399" font-size="10" text-anchor="middle">Straight: lines nearly in line</text>
            <text x="140" y="318" fill="#34d399" font-size="10" text-anchor="middle">Convex: Class II div 1</text>
            <text x="140" y="336" fill="#34d399" font-size="10" text-anchor="middle">Concave: Class III</text>
            <line x1="40" y1="80" x2="500" y2="80" stroke="#64748b" stroke-dasharray="5,4"/><text x="60" y="74" fill="#94a3b8" font-size="9">Hair line</text>
            <line x1="40" y1="176" x2="500" y2="176" stroke="#64748b" stroke-dasharray="5,4"/><text x="60" y="170" fill="#94a3b8" font-size="9">Supraorbital ridge</text>
            <line x1="40" y1="244" x2="500" y2="244" stroke="#64748b" stroke-dasharray="5,4"/><text x="60" y="238" fill="#94a3b8" font-size="9">Base of nose</text>
            <line x1="40" y1="404" x2="500" y2="404" stroke="#64748b" stroke-dasharray="5,4"/><text x="60" y="398" fill="#94a3b8" font-size="9">Inferior border of chin</text>
            <text x="470" y="130" fill="#c4b5fd" font-size="10" text-anchor="middle">1/3</text><text x="470" y="214" fill="#c4b5fd" font-size="10" text-anchor="middle">1/3</text><text x="470" y="330" fill="#c4b5fd" font-size="10" text-anchor="middle">1/3</text>
            <path d="M352 236 L326 246 L330 276" fill="none" stroke="#ef4444" stroke-width="2"/>
            <text x="420" y="256" fill="#fca5a5" font-size="10" text-anchor="middle">Nasolabial 110 deg</text>''' +
            _panel(540, 48, 256, 404, "KEY VALUES") +
            _lines(556, 96, ["Max base 2-3 mm ahead", "Finger test:", "  Class I hand even", "  Class II points up", "  Class III points down",
                             "FH-mand plane meet:", "  occiput = normal", "  beyond = low angle", "  anterior = high angle",
                             "Nose = 1/3 face height", "Upper lip = 1/3 lower face", "Lips: competent,", "  incompetent, potentially", "  incompetent, everted",
                             "Nasolabial angle:", "  smaller: proclined incisors", "  larger: retroclined incisors", "Third rugae = canine line",
                             "Blanch test: frenum"], size=10, step=18) +
            '</svg>')


def _svg_ch11_functional():
    return (_SVG_OPEN.format(w=820, h=420) + '''
            <rect width="820" height="420" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">REST POSITION, FREEWAY SPACE &amp; PATHS OF CLOSURE (OAS p146-147)</text>''' +
            _panel(24, 48, 380, 350, "REST POSITION (lateral)") + '''
            <path d="M90 150 L300 150 L300 190 L90 190 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
            <text x="195" y="174" fill="#94a3b8" font-size="10" text-anchor="middle">Maxillary teeth</text>
            <path d="M90 214 L300 214 L300 254 L90 254 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
            <text x="195" y="238" fill="#94a3b8" font-size="10" text-anchor="middle">Mandibular teeth</text>
            <line x1="320" y1="190" x2="320" y2="214" stroke="#f59e0b" stroke-width="2"/>
            <path d="M314 196 L320 190 L326 196 M314 208 L320 214 L326 208" fill="none" stroke="#f59e0b" stroke-width="2"/>
            <text x="336" y="200" fill="#fbbf24" font-size="10">3 mm</text><text x="336" y="214" fill="#fbbf24" font-size="9">(canine)</text>
            <circle cx="70" cy="110" r="5" fill="#10b981"/><text x="82" y="114" fill="#34d399" font-size="9.5">Nose mark</text>
            <circle cx="70" cy="300" r="5" fill="#10b981"/><text x="82" y="304" fill="#34d399" font-size="9.5">Chin mark</text>
            <line x1="70" y1="116" x2="70" y2="294" stroke="#10b981" stroke-dasharray="4,3"/>''' +
            _lines(40, 334, ["Rest distance minus occlusion distance = freeway space", "Record: phonetic (M, C, Mississippi), command, non-command",
                             "Measure: Vernier calipers, nose-chin marks, two cephalograms"], size=9.5, step=16) +
            _panel(420, 48, 376, 350, "PATHS OF CLOSURE") + '''
            <circle cx="608" cy="120" r="10" fill="#4c1d95" stroke="#a78bfa"/><text x="608" y="102" fill="#c4b5fd" font-size="10" text-anchor="middle">Rest</text>
            <path d="M608 132 L520 232" stroke="#10b981" stroke-width="2.5"/><path d="M520 232 L524 218 L532 226 Z" fill="#10b981"/>
            <path d="M608 132 L608 232" stroke="#f59e0b" stroke-width="2.5"/><path d="M608 232 L602 220 L614 220 Z" fill="#f59e0b"/>
            <path d="M608 132 L696 232" stroke="#ef4444" stroke-width="2.5"/><path d="M696 232 L684 226 L692 218 Z" fill="#ef4444"/>
            <text x="510" y="256" fill="#34d399" font-size="10.5" text-anchor="middle">Forward</text>
            <text x="608" y="256" fill="#fbbf24" font-size="10.5" text-anchor="middle">Lateral</text>
            <text x="706" y="256" fill="#fca5a5" font-size="10.5" text-anchor="middle">Backward</text>''' +
            _lines(436, 290, ["Forward: mild skeletal prenormalcy, edge to edge", "Lateral: prematurities, narrow maxillary arch",
                              "Backward: Class II div 2 (retroclined incisors)", "Mouth opening 40-45 mm; infantile swallow to 2 yr",
                              "Breathing tests: mirror, cotton, water, nares"], size=9.5, step=18) +
            '<text x="608" y="388" fill="#94a3b8" font-size="9" text-anchor="middle">Arrows schematic only, not to scale</text></svg>')


def _svg_ch11_records():
    return (_SVG_OPEN.format(w=820, h=440) + '''
            <rect width="820" height="440" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">PARALLELING vs BISECTING ANGLE &amp; DIAGNOSTIC SET-UP CUTS (OAS p150-152)</text>''' +
            _panel(24, 48, 250, 370, "PARALLELING (long cone)") + '''
            <path d="M120 120 L150 120 L156 200 L150 300 L120 300 L114 200 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
            <line x1="190" y1="110" x2="190" y2="310" stroke="#10b981" stroke-width="4"/><text x="200" y="104" fill="#34d399" font-size="10">Film</text>
            <line x1="60" y1="210" x2="186" y2="210" stroke="#f59e0b" stroke-width="2"/><path d="M186 210 L176 204 L176 216 Z" fill="#f59e0b"/>
            <text x="52" y="200" fill="#fbbf24" font-size="10">Central ray</text>''' +
            _lines(149, 350, ["Film parallel to long axis", "Ray at right angles to", "tooth and film; preferred"], size=10, step=16, anchor="middle") +
            _panel(286, 48, 250, 370, "BISECTING ANGLE") + '''
            <path d="M370 120 L400 120 L406 200 L400 300 L370 300 L364 200 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
            <line x1="404" y1="300" x2="470" y2="120" stroke="#10b981" stroke-width="4"/><text x="474" y="116" fill="#34d399" font-size="10">Film</text>
            <line x1="404" y1="300" x2="440" y2="120" stroke="#a78bfa" stroke-width="1.5" stroke-dasharray="5,4"/><text x="442" y="112" fill="#c4b5fd" font-size="9.5" text-anchor="end">Bisector</text>
            <line x1="330" y1="196" x2="424" y2="214" stroke="#f59e0b" stroke-width="2"/><path d="M424 214 L412 206 L410 218 Z" fill="#f59e0b"/>''' +
            _lines(411, 350, ["Ray at right angles to the", "plane bisecting the angle", "between tooth axis and film"], size=10, step=16, anchor="middle") +
            _panel(548, 48, 248, 370, "SET-UP CUTS (Kesling)") + '''
            <rect x="572" y="150" width="200" height="120" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>
            <path d="M582 150 Q602 120 622 150 M622 150 Q642 120 662 150 M662 150 Q682 120 702 150 M702 150 Q722 120 742 150 M742 150 Q757 128 762 150" fill="none" stroke="#e2e8f0" stroke-width="1.5"/>
            <line x1="572" y1="186" x2="772" y2="186" stroke="#ef4444" stroke-width="2" stroke-dasharray="6,4"/>
            <line x1="622" y1="138" x2="622" y2="186" stroke="#f59e0b" stroke-width="2"/><line x1="662" y1="138" x2="662" y2="186" stroke="#f59e0b" stroke-width="2"/><line x1="702" y1="138" x2="702" y2="186" stroke="#f59e0b" stroke-width="2"/><line x1="742" y1="138" x2="742" y2="186" stroke="#f59e0b" stroke-width="2"/>
            <text x="672" y="208" fill="#fca5a5" font-size="10" text-anchor="middle">Horizontal cut 3 mm apical</text>
            <text x="672" y="222" fill="#fca5a5" font-size="10" text-anchor="middle">to gingival margin</text>''' +
            _lines(672, 300, ["Vertical cuts separate teeth", "(fretsaw blade)", "Teeth reset in red wax", "Uses: test movements and", "extractions; motivation;", "tooth size - arch length"], size=10, step=16, anchor="middle") +
            '</svg>')


def _svg_ch11_advances():
    parts = [_SVG_OPEN.format(w=820, h=430), '<rect width="820" height="430" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">CONVENTIONAL TOMOGRAPHY &amp; XERORADIOGRAPHY (OAS p156-158)</text>',
             _panel(24, 48, 372, 364, "TOMOGRAPHY: MOVEMENT ABOUT A FULCRUM"),
             '''<rect x="80" y="86" width="60" height="26" rx="5" fill="#4c1d95" stroke="#a78bfa"/><text x="110" y="104" fill="#f8fafc" font-size="10" text-anchor="middle">Tube</text>
             <path d="M146 99 L206 99" stroke="#f59e0b" stroke-width="2"/><path d="M206 99 L196 93 L196 105 Z" fill="#f59e0b"/>
             <rect x="230" y="330" width="90" height="14" fill="#10b981"/><text x="275" y="362" fill="#34d399" font-size="10" text-anchor="middle">Film</text>
             <path d="M226 337 L166 337" stroke="#f59e0b" stroke-width="2"/><path d="M166 337 L176 331 L176 343 Z" fill="#f59e0b"/>
             <line x1="110" y1="112" x2="275" y2="330" stroke="#64748b" stroke-dasharray="5,4"/>
             <line x1="50" y1="221" x2="370" y2="221" stroke="#c4b5fd" stroke-width="2"/><circle cx="192" cy="221" r="6" fill="#a78bfa"/>
             <text x="300" y="214" fill="#c4b5fd" font-size="10">Fulcrum layer: sharp</text>
             <text x="300" y="180" fill="#94a3b8" font-size="10">Above: blurred</text><text x="300" y="268" fill="#94a3b8" font-size="10">Below: blurred</text>
             <text x="210" y="390" fill="#cbd5e1" font-size="10" text-anchor="middle">Tube and film move in opposite directions in parallel planes</text>''',
             _panel(424, 48, 372, 364, "XERORADIOGRAPHY (Carlson, 1937)")]
    steps = ["Selenium on aluminium plate, charged", "Exposure: selective discharge", "Latent image (charge pattern)",
             "Development: toner in processor", "Transfer to Xerox opaque paper", "Plate cleaned, reused up to 1000 times"]
    for i, s in enumerate(steps):
        y = 86 + i * 50
        parts.append(f'<rect x="450" y="{y}" width="320" height="34" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.2"/>')
        parts.append(f'<text x="610" y="{y + 22}" fill="#f8fafc" font-size="10.5" text-anchor="middle">{i + 1}. {s}</text>')
        if i < 5:
            parts.append(f'<path d="M610 {y + 34} L610 {y + 50}" stroke="#f59e0b" stroke-width="2"/>')
    parts.append('<text x="610" y="398" fill="#fbbf24" font-size="10" text-anchor="middle">Edge enhancement; positive or negative image; no dark room</text></svg>')
    return "".join(parts)


_CEPH_PTS = {
    "S": (170, 150), "N": (330, 128), "O": (298, 166), "P": (118, 168), "Ba": (132, 232), "Ar": (152, 214),
    "ANS": (348, 214), "PNS": (214, 220), "A": (338, 240), "B": (322, 322), "Pog": (330, 350),
    "Gn": (322, 364), "Me": (304, 372), "Go": (176, 330),
}


def _ceph_outline(ox, oy, labels=True, only=None):
    """Original schematic lateral skull outline with cephalometric points, offset by (ox, oy)."""
    t = lambda x, y: (x + ox, y + oy)
    out = [f'<path d="M{t(120,120)[0]} {t(120,120)[1]} Q{t(200,60)[0]} {t(200,60)[1]} {t(318,96)[0]} {t(318,96)[1]} '
           f'Q{t(336,110)[0]} {t(336,110)[1]} {t(330,128)[0]} {t(330,128)[1]} L{t(352,196)[0]} {t(352,196)[1]} '
           f'L{t(348,214)[0]} {t(348,214)[1]} Q{t(336,226)[0]} {t(336,226)[1]} {t(338,240)[0]} {t(338,240)[1]} '
           f'L{t(342,262)[0]} {t(342,262)[1]}" fill="none" stroke="#e2e8f0" stroke-width="1.6"/>',
           f'<path d="M{t(330,300)[0]} {t(330,300)[1]} Q{t(318,312)[0]} {t(318,312)[1]} {t(322,322)[0]} {t(322,322)[1]} '
           f'Q{t(336,336)[0]} {t(336,336)[1]} {t(330,350)[0]} {t(330,350)[1]} Q{t(326,366)[0]} {t(326,366)[1]} {t(304,372)[0]} {t(304,372)[1]} '
           f'Q{t(230,360)[0]} {t(230,360)[1]} {t(176,330)[0]} {t(176,330)[1]} L{t(152,214)[0]} {t(152,214)[1]}" fill="none" stroke="#e2e8f0" stroke-width="1.6"/>',
           f'<path d="M{t(150,160)[0]} {t(150,160)[1]} Q{t(170,175)[0]} {t(170,175)[1]} {t(190,160)[0]} {t(190,160)[1]}" fill="none" stroke="#94a3b8" stroke-width="1.4"/>',
           f'<path d="M{t(336,262)[0]} {t(336,262)[1]} L{t(350,292)[0]} {t(350,292)[1]} L{t(340,292)[0]} {t(340,292)[1]} Z" fill="#13223e" stroke="#cbd5e1"/>',
           f'<path d="M{t(330,300)[0]} {t(330,300)[1]} L{t(338,282)[0]} {t(338,282)[1]} L{t(330,282)[0]} {t(330,282)[1]} Z" fill="#13223e" stroke="#cbd5e1"/>']
    for k, (x, y) in _CEPH_PTS.items():
        if only and k not in only:
            continue
        X, Y = t(x, y)
        out.append(f'<circle cx="{X}" cy="{Y}" r="3.5" fill="#f59e0b"/>')
        if labels:
            # points that lie close together or on a line get their name on the free side
            dx, dy, side = {"Ba": (-7, 4, "end"), "B": (-7, 3, "end"), "Me": (0, -8, "middle"), "Gn": (7, 9, "start")}.get(k, (6, -5, "start"))
            out.append(f'<text x="{X + dx}" y="{Y + dy}" fill="#fbbf24" font-size="9.5" text-anchor="{side}">{k}</text>')
    return "".join(out)


def _pt(k, ox, oy):
    x, y = _CEPH_PTS[k]
    return x + ox, y + oy


def _ln(a, b, ox, oy, colour, dash=False, width=1.6):
    (x1, y1), (x2, y2) = _pt(a, ox, oy), _pt(b, ox, oy)
    d = ' stroke-dasharray="5,4"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}" stroke-width="{width}"{d}/>'


def _svg_ch12_cephalostat():
    return (_SVG_OPEN.format(w=820, h=430) + '''
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">CEPHALOSTAT SET-UP &amp; SOURCES OF ERROR (OAS p161-163, p177)</text>''' +
            _panel(24, 48, 470, 364, "TOP VIEW: SOURCE, HEAD HOLDER, FILM") + '''
            <rect x="44" y="200" width="60" height="40" rx="6" fill="#4c1d95" stroke="#a78bfa"/><text x="74" y="224" fill="#f8fafc" font-size="10" text-anchor="middle">X-ray</text>
            <ellipse cx="360" cy="220" rx="46" ry="58" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>
            <text x="337" y="212" fill="#94a3b8" font-size="9.5" text-anchor="middle">Head</text>
            <line x1="360" y1="150" x2="360" y2="290" stroke="#64748b" stroke-dasharray="4,3"/><text x="360" y="304" fill="#94a3b8" font-size="9" text-anchor="middle">mid-sagittal plane</text>
            <rect x="308" y="214" width="8" height="12" fill="#10b981"/><rect x="404" y="214" width="8" height="12" fill="#10b981"/>
            <text x="300" y="206" fill="#34d399" font-size="9.5" text-anchor="end">Ear rod</text><text x="412" y="206" fill="#34d399" font-size="9.5">Ear rod</text>
            <rect x="452" y="150" width="12" height="140" fill="#10b981"/><text x="458" y="140" fill="#34d399" font-size="10" text-anchor="middle">Film</text>
            <line x1="104" y1="220" x2="314" y2="220" stroke="#f59e0b" stroke-width="2"/>
            <path d="M104 250 L360 250" stroke="#fbbf24" stroke-width="1.2"/><path d="M104 246 L104 254 M360 246 L360 254" stroke="#fbbf24"/>
            <text x="214" y="268" fill="#fbbf24" font-size="10.5" text-anchor="middle">5 feet (152.4 cm) source to mid-sagittal plane</text>''' +
            _lines(44, 330, ["Ear rods: stop movement in the horizontal plane", "Orbital pointer: lower border of LEFT orbit - vertical stabilization",
                             "Forehead clamp: above the nasal bridge - supports upper face", "Constant head position and distance: serial films comparable"], size=10, step=18) +
            _panel(510, 48, 286, 364, "ERRORS (TABLE 4) AND FIXES") +
            _lines(526, 92, ["1. Projection", "  Magnification: long focus-object,", "  short object-film, angular measures",
                             "  Dual images: take the midpoint", "  Rotation: ear rods, orbital pointer,", "  forehead rest",
                             "2. Measuring system", "  Computer plotters, digitizers",
                             "3. Landmark identification", "  Image: recommended films, grids,", "  stabilize; too high kV = poor contrast",
                             "  Definition: porion hard to find;", "  average multiple identifications", "  Bias: same tracer; randomize;",
                             "  double blind"], size=9.8, step=19) +
            '</svg>')


def _svg_ch12_landmarks():
    ox, oy = 20, 20
    return (_SVG_OPEN.format(w=820, h=450) + '''
            <rect width="820" height="450" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">LATERAL CEPHALOMETRIC LANDMARKS &amp; PLANES (OAS p163-167)</text>''' +
            _panel(24, 48, 470, 384, "SCHEMATIC TRACING (not to scale)") +
            _ln("S", "N", ox, oy, "#a78bfa") + _ln("P", "O", ox, oy, "#10b981") + _ln("PNS", "ANS", ox, oy, "#38bdf8") +
            _ln("Go", "Me", ox, oy, "#ef4444") + _ln("N", "Pog", ox, oy, "#f472b6", dash=True) + _ln("Ba", "N", ox, oy, "#64748b", dash=True) +
            _ln("S", "Gn", ox, oy, "#fbbf24", dash=True, width=1.2) +
            _ceph_outline(ox, oy) +
            _panel(510, 48, 286, 384, "KEY") +
            _lines(526, 92, ["SN (violet): anterior cranial base", "FH Po-Or (green)", "Palatal ANS-PNS (blue)",
                             "Mandibular Go-Me (red) - Downs", "  Go-Gn Steiner; tangent Tweed", "Facial plane N-Pog (pink, dashed)",
                             "Ba-N (grey, dashed): cranial base", "S-Gn (amber, dashed): Y axis", "A = subspinale; B = supramentale",
                             "Prosthion = supradentale", "Constructed: S, Go, Gn", "E plane: soft tissue nose to chin",
                             "Facial axis: Ptm to Gn", "Bolton plane: Bolton point to N"], size=9.8, step=21) +
            '</svg>')


def _svg_ch12_downs():
    ox, oy = 20, 20
    return (_SVG_OPEN.format(w=820, h=450) + '''
            <rect width="820" height="450" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">DOWNS ANALYSIS: SKELETAL &amp; DENTAL ANGLES (OAS p169-172)</text>''' +
            _panel(24, 48, 470, 384, "ANGLES ON THE TRACING") +
            _ln("P", "O", ox, oy, "#10b981", width=2) + _ln("N", "Pog", ox, oy, "#f472b6", width=2) +
            _ln("N", "A", ox, oy, "#38bdf8") + _ln("A", "Pog", ox, oy, "#38bdf8") + _ln("Go", "Me", ox, oy, "#ef4444", width=2) +
            _ln("S", "Gn", ox, oy, "#fbbf24", dash=True) +
            _ceph_outline(ox, oy, only=["S", "N", "O", "P", "A", "B", "Pog", "Gn", "Me", "Go"]) +
            '<text x="150" y="410" fill="#94a3b8" font-size="9.5">FH green; facial plane pink; N-A-Pog blue; MP red; Y axis amber</text>' +
            _panel(510, 48, 286, 384, "NORMS (mean, range)") +
            _lines(526, 92, ["SKELETAL", "Facial angle 87.8 (82 to 95)", "Convexity 0 (-8.5 to 10)", "A-B plane -4.6 (-9 to 0)",
                             "Mandibular plane 21.9 (17 to 28)", "Y axis 59 text / 59.4 table (53-66)",
                             "DENTAL", "Cant of occlusal plane 9.3 (1.5-14)", "Inter-incisal 135.4 (130-150.5)",
                             "L1 to occlusal plane 14.5 (3.5-20)", "L1 to MP 1.4 (-8.5 or -8.7 to 7)", "U1 to A-Pog 2.7 mm (-1 to 5)",
                             "Sample: 20 Caucasians, 12-17 yr", "5 skeletal + 5 dental"], size=9.8, step=21) +
            '</svg>')


def _svg_ch12_tweed_wits():
    return (_SVG_OPEN.format(w=820, h=430) + '''
            <rect width="820" height="430" fill="#0b1329" rx="12"/>
            <text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">STEINER, TWEED TRIANGLE &amp; WITS APPRAISAL (OAS p172-178)</text>''' +
            _panel(24, 48, 250, 364, "STEINER AT NASION") + '''
            <circle cx="70" cy="110" r="4" fill="#f59e0b"/><text x="56" y="104" fill="#fbbf24" font-size="10">S</text>
            <circle cx="220" cy="100" r="4" fill="#f59e0b"/><text x="228" y="98" fill="#fbbf24" font-size="10">N</text>
            <circle cx="212" cy="230" r="4" fill="#f59e0b"/><text x="222" y="234" fill="#fbbf24" font-size="10">A</text>
            <circle cx="196" cy="320" r="4" fill="#f59e0b"/><text x="206" y="324" fill="#fbbf24" font-size="10">B</text>
            <line x1="70" y1="110" x2="220" y2="100" stroke="#a78bfa" stroke-width="2"/>
            <line x1="220" y1="100" x2="212" y2="230" stroke="#38bdf8" stroke-width="2"/>
            <line x1="220" y1="100" x2="196" y2="320" stroke="#ef4444" stroke-width="2"/>''' +
            _lines(40, 352, ["SNA 82 | SNB 80 | ANB 2", "SN-GoGn 32 | occlusal 14.5", "U1-NA 22 deg, 4 mm", "L1-NB 25 deg, 4 mm"], size=10, step=15) +
            _panel(286, 48, 250, 364, "TWEED TRIANGLE") + '''
            <line x1="300" y1="120" x2="524" y2="120" stroke="#10b981" stroke-width="2"/><text x="304" y="112" fill="#34d399" font-size="9.5">FH</text>
            <line x1="300" y1="120" x2="470" y2="320" stroke="#ef4444" stroke-width="2"/><text x="304" y="240" fill="#fca5a5" font-size="9.5">Mandibular plane</text>
            <line x1="470" y1="320" x2="500" y2="120" stroke="#f59e0b" stroke-width="2"/><text x="500" y="240" fill="#fbbf24" font-size="9.5">L1 axis</text>
            <text x="340" y="138" fill="#e2e8f0" font-size="10">FMPA 25</text><text x="450" y="138" fill="#e2e8f0" font-size="10">FMIA 65</text>
            <text x="482" y="318" fill="#e2e8f0" font-size="10">IMPA 90</text>''' +
            _lines(300, 352, ["FMPA 25 (16-35)", "IMPA 90 (85-95)", "FMIA 65 (60-75)", "Lower incisor position; prognosis"], size=10, step=15) +
            _panel(548, 48, 248, 364, "WITS APPRAISAL") + '''
            <line x1="560" y1="220" x2="784" y2="220" stroke="#a78bfa" stroke-width="2"/><text x="566" y="212" fill="#c4b5fd" font-size="9">Functional occlusal plane</text>
            <circle cx="700" cy="140" r="4" fill="#f59e0b"/><text x="708" y="138" fill="#fbbf24" font-size="10">A</text>
            <circle cx="676" cy="300" r="4" fill="#f59e0b"/><text x="684" y="304" fill="#fbbf24" font-size="10">B</text>
            <line x1="700" y1="140" x2="700" y2="220" stroke="#38bdf8" stroke-dasharray="4,3"/><line x1="676" y1="300" x2="676" y2="220" stroke="#38bdf8" stroke-dasharray="4,3"/>
            <text x="704" y="236" fill="#e2e8f0" font-size="10">AO</text><text x="652" y="236" fill="#e2e8f0" font-size="10">BO</text>''' +
            _lines(562, 340, ["Males: BO 1 mm ahead of AO", "Females: AO and BO coincide", "Class II: BO behind AO (+)", "Class III: BO ahead of AO (-)"], size=9.8, step=16) +
            '</svg>')


def _phalanx_stage(x, y, stage, colour="#e2e8f0"):
    """Epiphysis over diaphysis: 1 equal width, 2 capping, 3 fusion."""
    dia = f'<rect x="{x}" y="{y + 26}" width="30" height="60" rx="6" fill="#13223e" stroke="{colour}" stroke-width="1.5"/>'
    if stage == 1:
        epi = f'<rect x="{x}" y="{y + 8}" width="30" height="12" rx="4" fill="#4c1d95" stroke="#a78bfa"/>'
    elif stage == 2:
        epi = f'<path d="M{x - 4} {y + 30} Q{x - 4} {y + 8} {x + 15} {y + 8} Q{x + 34} {y + 8} {x + 34} {y + 30} L{x + 28} {y + 24} L{x + 2} {y + 24} Z" fill="#4c1d95" stroke="#a78bfa"/>'
    else:
        epi = f'<rect x="{x}" y="{y + 10}" width="30" height="18" rx="4" fill="#13223e" stroke="{colour}" stroke-width="1.5"/>'
        dia = f'<rect x="{x}" y="{y + 10}" width="30" height="76" rx="6" fill="#13223e" stroke="{colour}" stroke-width="1.5"/>'
    return dia + epi


def _svg_ch13_hand_wrist():
    parts = [_SVG_OPEN.format(w=820, h=440), '<rect width="820" height="440" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">HAND-WRIST BONES &amp; PHALANGEAL OSSIFICATION STAGES (OAS p180-182)</text>',
             _panel(24, 48, 470, 374, "HAND-WRIST (schematic, palm view)")]
    # forearm
    parts.append('<rect x="170" y="350" width="50" height="60" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><text x="195" y="384" fill="#94a3b8" font-size="9.5" text-anchor="middle">Radius</text>')
    parts.append('<rect x="290" y="355" width="40" height="55" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><text x="310" y="386" fill="#94a3b8" font-size="9.5" text-anchor="middle">Ulna</text>')
    prox = ["Scaph", "Lunate", "Triq", "Pisi"]
    dist = ["Trapz", "Trapd", "Capit", "Ham"]
    for i, n in enumerate(prox):
        parts.append(f'<rect x="{168 + i * 42}" y="306" width="38" height="34" rx="8" fill="#13223e" stroke="#38bdf8" stroke-width="1.3"/><text x="{187 + i * 42}" y="327" fill="#7dd3fc" font-size="8.5" text-anchor="middle">{n}</text>')
    for i, n in enumerate(dist):
        parts.append(f'<rect x="{168 + i * 42}" y="266" width="38" height="34" rx="8" fill="#13223e" stroke="#10b981" stroke-width="1.3"/><text x="{187 + i * 42}" y="287" fill="#34d399" font-size="8.5" text-anchor="middle">{n}</text>')
    # metacarpals and fingers
    for i in range(5):
        x = 120 + i * 52 if i else 110
        top = 200 if i else 225
        parts.append(f'<rect x="{x + 50}" y="{top}" width="18" height="{262 - top}" rx="6" fill="#13223e" stroke="#e2e8f0"/>')
        segs = 2 if i == 0 else 3
        y = top - 6
        for s in range(segs):
            h = 26 - s * 5
            y -= h + 4
            parts.append(f'<rect x="{x + 51}" y="{y}" width="16" height="{h}" rx="5" fill="#13223e" stroke="#cbd5e1"/>')
    parts.append('<circle cx="176" cy="232" r="6" fill="#f59e0b"/><text x="96" y="236" fill="#fbbf24" font-size="9.5">Sesamoid</text>')
    parts.append(_panel(510, 48, 286, 374, "PHALANX: 3 STAGES (Fig 2)"))
    for i, lab in enumerate(["1 Equal", "2 Capping", "3 Fusion"]):
        x = 540 + i * 88
        parts.append(_phalanx_stage(x, 100, i + 1))
        parts.append(f'<text x="{x + 15}" y="212" fill="#c4b5fd" font-size="10" text-anchor="middle">{lab}</text>')
    parts.append(_lines(528, 246, ["Proximal carpals (blue):", "  scaphoid, lunate, triquetral, pisiform", "Distal carpals (green):",
                                   "  trapezium, trapezoid, capitate, hamate", "Each carpal: one primary centre",
                                   "Metacarpals 1-5, thumb to little finger", "1st metacarpal: secondary centre proximal",
                                   "Phalanges: 3 per finger, thumb 2", "Epiphysis caps diaphysis like a cap"], size=9.8, step=19))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch13_growth_curve():
    parts = [_SVG_OPEN.format(w=820, h=440), '<rect width="820" height="440" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">BJORK, GRAVE &amp; BROWN STAGES ON THE PUBERTAL SPURT (OAS p182-185)</text>',
             _panel(24, 48, 520, 374, "GROWTH VELOCITY (schematic, not to scale)"),
             '<line x1="60" y1="380" x2="520" y2="380" stroke="#64748b"/><line x1="60" y1="380" x2="60" y2="80" stroke="#64748b"/>',
             '<text x="290" y="406" fill="#94a3b8" font-size="9.5" text-anchor="middle">Age</text>',
             '<text x="48" y="230" fill="#94a3b8" font-size="9.5" text-anchor="middle" transform="rotate(-90 48 230)">Velocity</text>',
             '<path d="M60 300 Q150 320 200 300 Q260 270 300 120 Q330 90 360 200 Q400 330 520 360" fill="none" stroke="#a78bfa" stroke-width="2.5"/>']
    # the number and the words stand beside the curve, not on it: (x, y, side) of each
    below, right, left = ((0, -12, "middle"), (0, 20, "middle")), ((-12, -2, "end"), (12, 14, "start")), ((0, -12, "middle"), (-14, 2, "end"))
    marks = [(110, 312, "1", "3 yr before peak", below), (250, 260, "4", "onset: sesamoid", right), (305, 112, "5", "peak: capping", left),
             (370, 230, "6", "end of spurt", ((14, -4, "start"), (14, 9, "start"))), (500, 356, "9", "radius fused", below)]
    for x, y, s, t, (n, w) in marks:
        parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#f59e0b"/><text x="{x + n[0]}" y="{y + n[1]}" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="{n[2]}">{s}</text>')
        parts.append(f'<text x="{x + w[0]}" y="{y + w[1]}" fill="#cbd5e1" font-size="9" text-anchor="{w[2]}">{t}</text>')
    parts.append(_panel(560, 48, 236, 374, "AGES (M / F, Schopf)"))
    parts.append(_lines(576, 92, ["1  10.6 / 8.1  PP2 equal", "2  12.0 / 8.1  MP3 equal", "3  12.6 / 9.6  hamate, pisiform,", "      radius equal",
                                  "4  13.0 / 10.6  ulnar sesamoid", "5  14.0 / 1.0 (as printed)", "      MP3, PP1, radius cap",
                                  "6  15.0 / 13.0  DP3 union", "7  15.9 / 13.3  PP5 union", "8  15.9 / 13.9  MP3 fusion",
                                  "9  18.5 / 16.0  radius fusion", "Fishman: 11 SMIs, 1982", "Singer: 6 stages, 1980"], size=9.6, step=22))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch13_cvmi():
    parts = [_SVG_OPEN.format(w=820, h=400), '<rect width="820" height="400" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">CERVICAL VERTEBRAE MATURATION: HASSEL AND FARMAN (OAS p189-191)</text>']
    names = ["Initiation", "Acceleration", "Transition", "Deceleration", "Maturation", "Completion"]
    growth = ["80-100%", "65-85%", "25-65%", "10-25%", "5-10%", "little/none"]
    conc = [(0, 0, 0), (4, 4, 0), (7, 7, 3), (7, 7, 7), (10, 10, 10), (13, 13, 13)]
    for i in range(6):
        x = 30 + i * 130
        parts.append(_panel(x, 48, 120, 334, names[i]))
        c2, c3, c4 = conc[i]
        # C2 lower border
        parts.append(f'<path d="M{x + 25} 90 L{x + 95} 90 L{x + 95} 130 Q{x + 60} {130 - c2} {x + 25} 130 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
        parts.append(f'<text x="{x + 60}" y="116" fill="#94a3b8" font-size="9" text-anchor="middle">C2</text>')
        for j, (yy, cc) in enumerate([(150, c3), (230, c4)]):
            h = [34, 44, 52, 58, 62, 68][i]
            front = h - [14, 6, 0, 0, 0, 0][i]
            parts.append(f'<path d="M{x + 25} {yy + h - front} L{x + 95} {yy} L{x + 95} {yy + h} Q{x + 60} {yy + h - cc} {x + 25} {yy + h} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
            parts.append(f'<text x="{x + 60}" y="{yy + h / 2 + 8}" fill="#94a3b8" font-size="9" text-anchor="middle">C{3 + j}</text>')
        parts.append(f'<text x="{x + 60}" y="330" fill="#fbbf24" font-size="10.5" font-weight="700" text-anchor="middle">{growth[i]}</text>')
        parts.append(f'<text x="{x + 60}" y="348" fill="#94a3b8" font-size="8.5" text-anchor="middle">growth expected</text>')
    parts.append('<text x="410" y="394" fill="#c4b5fd" font-size="9.5" text-anchor="middle">Bodies: wedge, rectangular, square, taller; lower-border concavities appear C2, then C3, then C4 (schematic)</text></svg>')
    return "".join(parts)


def _arch_teeth(cx, cy, rx, ry, upper=True):
    """Positions of 14 teeth (7 per side, central to second molar) on a half-ellipse arch."""
    import math
    pts = []
    for side in (-1, 1):
        for k in range(7):
            ang = math.radians(8 + k * 13.5)
            x = cx + side * rx * math.sin(ang)
            y = cy - ry * math.cos(ang) if upper else cy + ry * math.cos(ang)
            pts.append((side, k, round(x, 1), round(y, 1)))
    return pts


def _arch_svg(cx, cy, rx, ry, upper=True):
    out = []
    for side, k, x, y in _arch_teeth(cx, cy, rx, ry, upper):
        r = 9 if k < 3 else (11 if k < 5 else 14)
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.3"/>')
    return "".join(out)


def _tooth_xy(cx, cy, rx, ry, side, k, upper=True):
    for s, kk, x, y in _arch_teeth(cx, cy, rx, ry, upper):
        if s == side and kk == k:
            return x, y


def _svg_ch14_carey_howe():
    cx = 200
    parts = [_SVG_OPEN.format(w=820, h=440), '<rect width="820" height="440" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">CAREY\'S BRASS WIRE &amp; ASHLEY HOWE\'S ARCH WIDTHS (OAS p193-195)</text>',
             _panel(24, 48, 370, 374, "CAREY: LOWER ARCH (schematic)")]
    parts.append(_arch_svg(cx, 110, 150, 230, upper=False))
    pts = [(_tooth_xy(cx, 110, 150, 230, s, k, upper=False)) for s, k in [(-1, 5), (-1, 4), (-1, 3), (-1, 2), (-1, 1), (-1, 0), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5)]]
    d = "M" + " L".join(f"{x} {y + 6}" for x, y in pts)
    parts.append(f'<path d="{d}" fill="none" stroke="#f59e0b" stroke-width="2.5"/>')
    parts.append(_lines(44, 388, ["Wire: mesial of 6 over premolar buccal cusps and incisors to opposite 6",
                                  "Tooth material: 5 to 5  |  0-2.5 strip, 2.5-5 extract 5s, >5 extract 4s"], size=9.5, step=16))
    parts.append(_panel(410, 48, 386, 374, "ASHLEY HOWE: UPPER ARCH"))
    ucx, ucy = 603, 330
    parts.append(_arch_svg(ucx, ucy, 150, 230, upper=True))
    (x1, y1), (x2, y2) = _tooth_xy(ucx, ucy, 150, 230, -1, 3), _tooth_xy(ucx, ucy, 150, 230, 1, 3)
    parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#10b981" stroke-width="2"/><text x="{ucx}" y="{y1 - 6}" fill="#34d399" font-size="10" text-anchor="middle">PMD (4 to 4 buccal cusp tips)</text>')
    (x1, y1), (x2, y2) = _tooth_xy(ucx, ucy, 150, 230, -1, 3), _tooth_xy(ucx, ucy, 150, 230, 1, 3)
    parts.append(f'<line x1="{x1 + 26}" y1="{y1 + 48}" x2="{x2 - 26}" y2="{y2 + 48}" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5,3"/><text x="{ucx}" y="{y1 + 66}" fill="#7dd3fc" font-size="10" text-anchor="middle">PMBAW (canine fossa to fossa, apical base)</text>')
    parts.append(_lines(430, 376, ["PMBAW % = PMBAW x 100 / TTM (12 teeth)", "37 or less: extract | 44 or more: non-extraction",
                                   "PMBAW &gt; PMD: expansion possible"], size=9.5, step=15))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch14_pont():
    ucx, ucy = 300, 400
    parts = [_SVG_OPEN.format(w=820, h=430), '<rect width="820" height="430" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">PONT\'S, LINDER HARTH &amp; KORKHAUS ARCH WIDTHS (OAS p195-196)</text>',
             _panel(24, 48, 520, 364, "UPPER ARCH (schematic)"), _arch_svg(ucx, ucy, 190, 260, upper=True)]
    (a, b), (c, d) = _tooth_xy(ucx, ucy, 190, 260, -1, 1), _tooth_xy(ucx, ucy, 190, 260, 1, 1)
    parts.append(f'<path d="M{a - 10} {b - 20} Q{ucx} {b - 50} {c + 10} {d - 20}" fill="none" stroke="#f472b6" stroke-width="2"/><text x="{ucx}" y="{b - 52}" fill="#f9a8d4" font-size="10" text-anchor="middle">S.I. = 4 maxillary incisors</text>')
    (a, b), (c, d) = _tooth_xy(ucx, ucy, 190, 260, -1, 3), _tooth_xy(ucx, ucy, 190, 260, 1, 3)
    parts.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#10b981" stroke-width="2"/><text x="{ucx}" y="{b + 16}" fill="#34d399" font-size="10" text-anchor="middle">MPV: distal pits of 4s</text>')
    parts.append(f'<line x1="{ucx}" y1="{b}" x2="{ucx}" y2="{_tooth_xy(ucx, ucy, 190, 260, 1, 0)[1]}" stroke="#fbbf24" stroke-width="1.5" stroke-dasharray="4,3"/><text x="{ucx + 6}" y="{b - 40}" fill="#fbbf24" font-size="9.5">Korkhaus</text>')
    (a, b), (c, d) = _tooth_xy(ucx, ucy, 190, 260, -1, 5), _tooth_xy(ucx, ucy, 190, 260, 1, 5)
    parts.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#38bdf8" stroke-width="2"/><text x="{ucx}" y="{b + 16}" fill="#7dd3fc" font-size="10" text-anchor="middle">MMV: mesial pits of 6s</text>')
    parts.append(_panel(560, 48, 236, 364, "FORMULAS"))
    parts.append(_lines(576, 92, ["PONT (1909)", "CPV = SI x 100 / 80", "CMV = SI x 100 / 64", "", "LINDER HARTH",
                                  "CPV = SI x 100 / 85", "CMV = SI x 100 / 64", "", "KORKHAUS", "Linder Harth widths +",
                                  "inter-premolar midpoint", "to incisors: longer =", "proclined, shorter =", "retroclined",
                                  "", "Measured &lt; calculated:", "expansion needed"], size=10, step=18))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch14_bolton_moyers():
    cx = 200
    parts = [_SVG_OPEN.format(w=820, h=430), '<rect width="820" height="430" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">MOYERS SPACE ANALYSIS &amp; BOLTON RATIOS (OAS p196-198)</text>',
             _panel(24, 48, 370, 364, "MOYERS: LOWER ARCH"), _arch_svg(cx, 80, 150, 200, upper=False)]
    (a, b), (c, d) = _tooth_xy(cx, 80, 150, 200, -1, 1, False), _tooth_xy(cx, 80, 150, 200, 1, 1, False)
    parts.append(f'<path d="M{a - 10} {b + 20} Q{cx} {b + 50} {c + 10} {d + 20}" fill="none" stroke="#f472b6" stroke-width="2"/><text x="{cx}" y="{b + 62}" fill="#f9a8d4" font-size="10" text-anchor="middle">Sum of 4 lower incisors</text>')
    for s in (-1, 1):
        (x1, y1), (x2, y2) = _tooth_xy(cx, 80, 150, 200, s, 1, False), _tooth_xy(cx, 80, 150, 200, s, 5, False)
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#f59e0b" stroke-width="3" opacity="0.8"/>')
    parts.append(_lines(44, 352, ["Space: distal of 2 to mesial of 6 (amber)", "Predict 3+4+5 from chart at 75%",
                                  "Predicted &gt; space: crowding expected", "Radiographic: Y1 = X1 x Y2 / X2"], size=9.8, step=16))
    parts.append(_panel(410, 48, 386, 364, "BOLTON TOOTH SIZE RATIOS"))
    parts.append(_lines(430, 96, ["OVERALL RATIO (12 teeth, mesial to 7s)", "Md 12 x 100 / Mx 12 = 91.3%",
                                  "  Less: maxillary excess", "    = Mx 12 - (Md 12 x 100 / 91.3)", "  More: mandibular excess",
                                  "    = Md 12 - (Mx 12 x 91.3 / 100)", "", "ANTERIOR RATIO (6 teeth, mesial to 4s)",
                                  "Md 6 x 100 / Mx 6 = 77.2%", "  Less: maxillary anterior excess", "    = Mx 6 - (Md 6 x 100 / 77.2)",
                                  "  More: mandibular anterior excess", "    = Md 6 - (Mx 6 x 77.2 / 100)"], size=10.2, step=21))
    parts.append('</svg>')
    return "".join(parts)


def _root_socket(x, y, h=200, tilt=0, pdl_left=10, pdl_right=10):
    """Tooth root (single-rooted) in a socket with adjustable PDL widths. x,y = crown centre top."""
    w = 56
    out = [f'<g transform="rotate({tilt} {x} {y + h / 2})">']
    out.append(f'<rect x="{x - w / 2 - pdl_left - 26}" y="{y + 50}" width="{w + pdl_left + pdl_right + 52}" height="{h - 30}" fill="#334155" rx="6"/>')
    out.append(f'<path d="M{x - w / 2 - pdl_left} {y + 50} L{x - w / 2 - pdl_left + 6} {y + h + 6} Q{x} {y + h + 26} {x + w / 2 + pdl_right - 6} {y + h + 6} L{x + w / 2 + pdl_right} {y + 50} Z" fill="#0f766e" opacity="0.55"/>')
    out.append(f'<path d="M{x - w / 2} {y + 50} L{x - w / 2 + 8} {y + h} Q{x} {y + h + 18} {x + w / 2 - 8} {y + h} L{x + w / 2} {y + 50} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
    out.append(f'<path d="M{x - w / 2 - 6} {y + 50} Q{x - w / 2 - 8} {y} {x} {y - 6} Q{x + w / 2 + 8} {y} {x + w / 2 + 6} {y + 50} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
    out.append('</g>')
    return "".join(out)


def _svg_ch15_pressure_tension():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">HISTOLOGY OF TOOTH MOVEMENT: MILD FORCE (OAS p201-203)</text>',
             _panel(24, 48, 420, 384, "PRESSURE AND TENSION SIDES"),
             _root_socket(234, 110, h=220, pdl_left=4, pdl_right=20)]
    parts.append('<path d="M410 150 L330 150" stroke="#f59e0b" stroke-width="3"/><path d="M322 150 L334 144 L334 156 Z" fill="#f59e0b"/>')
    parts.append('<text x="424" y="140" fill="#fbbf24" font-size="10.5" text-anchor="end">Orthodontic force</text>')
    parts.append('<text x="150" y="330" fill="#fca5a5" font-size="9.5" text-anchor="middle">Pressure</text><text x="332" y="330" fill="#6ee7b7" font-size="9.5" text-anchor="middle">Tension</text>')
    for yy in (190, 230, 270):
        parts.append(f'<path d="M{176} {yy} q-6 6 0 12" fill="none" stroke="#f87171" stroke-width="2"/><circle cx="170" cy="{yy + 6}" r="3" fill="#f87171"/>')
        parts.append(f'<circle cx="{300}" cy="{yy + 6}" r="3.5" fill="#34d399"/>')
    parts.append(_lines(44, 364, ["PRESSURE side (direction of movement):", "PDL to about 1/3rd; osteoclasts in Howship's lacunae;",
                                  "frontal resorption"], colour="#fca5a5", size=10, step=15))
    parts.append(_lines(44, 410, ["TENSION side: PDL stretched; osteoblasts lay osteoid -> woven bone"], colour="#6ee7b7", size=10))
    parts.append(_panel(460, 48, 336, 384, "SECONDARY REMODELING (labial move)"))
    parts.append('<rect x="520" y="120" width="34" height="220" fill="#334155" rx="6"/><rect x="700" y="120" width="34" height="220" fill="#334155" rx="6"/>')
    parts.append('<rect x="590" y="110" width="70" height="240" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5" rx="20"/>')
    parts.append('<text x="537" y="110" fill="#94a3b8" font-size="10" text-anchor="middle">Labial plate</text><text x="717" y="110" fill="#94a3b8" font-size="10" text-anchor="middle">Lingual plate</text>')
    parts.append('<path d="M660 230 L585 230" stroke="#f59e0b" stroke-width="3"/><path d="M576 230 L588 224 L588 236 Z" fill="#f59e0b"/>')
    parts.append('<line x1="512" y1="130" x2="512" y2="330" stroke="#34d399" stroke-width="4"/><text x="500" y="364" fill="#6ee7b7" font-size="10" text-anchor="middle">+ outer labial</text>')
    parts.append('<line x1="742" y1="130" x2="742" y2="330" stroke="#f87171" stroke-width="4" stroke-dasharray="6,4"/><text x="742" y="364" fill="#fca5a5" font-size="10" text-anchor="middle">- outer lingual</text>')
    parts.append(_lines(628, 396, ["Deposition outer labial, resorption lingual:", "plate thickness maintained"], size=10, step=15, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch15_phases():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">PHASES OF TOOTH MOVEMENT &amp; SITES OF HYALINIZATION (OAS p204-206)</text>',
             _panel(24, 48, 470, 384, "BURSTONE: TOOTH MOVEMENT vs TIME")]
    ox, oy = 70, 380
    parts.append(f'<line x1="{ox}" y1="{oy}" x2="470" y2="{oy}" stroke="#94a3b8"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="90" stroke="#94a3b8"/>')
    parts.append(f'<text x="{ox - 8}" y="{oy - 140}" fill="#94a3b8" font-size="10" text-anchor="end">1 mm</text><text x="{ox - 8}" y="100" fill="#94a3b8" font-size="10" text-anchor="end">2 mm</text>')
    parts.append(f'<line x1="190" y1="90" x2="190" y2="{oy}" stroke="#f87171" stroke-dasharray="3,3"/><line x1="350" y1="90" x2="350" y2="{oy}" stroke="#f87171" stroke-dasharray="3,3"/>')
    parts.append(f'<path d="M{ox} {oy} Q110 280 190 288 L350 284 Q400 270 470 190" fill="none" stroke="#f59e0b" stroke-width="3"/>')
    for lx, lab in ((130, "Initial phase"), (270, "Lag phase"), (410, "Post lag phase")):
        parts.append(f'<text x="{lx}" y="402" fill="#cbd5e1" font-size="10.5" text-anchor="middle">{lab}</text>')
    parts.append(f'<text x="38" y="320" fill="#94a3b8" font-size="10" text-anchor="middle" transform="rotate(-90 38 320)">Tooth movement</text>')
    parts.append(_lines(80, 120, ["0.4-0.9 mm in", "about 1 week"], colour="#fbbf24", size=9.5, step=13))
    parts.append(_lines(200, 120, ["Undermining resorption", "2-3 weeks (up to 10)"], colour="#fca5a5", size=9.5, step=13))
    parts.append(_lines(360, 120, ["Frontal resorption", "direct, rapid"], colour="#6ee7b7", size=9.5, step=13))
    parts.append(_panel(510, 48, 286, 384, "HYALINIZATION SITES"))
    for i, (lab, marks) in enumerate([("Tipping", [(0.1,)]), ("Excess tipping", [(0.1,), (0.9,)]), ("Bodily", [(0.5,)])]):
        x = 560 + i * 92
        parts.append(f'<path d="M{x - 18} 110 L{x - 10} 330 Q{x} 346 {x + 10} 330 L{x + 18} 110 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
        for (f,) in marks:
            yy = 110 + f * 220
            parts.append(f'<ellipse cx="{x - 22}" cy="{yy}" rx="7" ry="14" fill="#f472b6" opacity="0.85"/>')
        parts.append(f'<text x="{x}" y="370" fill="#cbd5e1" font-size="10" text-anchor="middle">{lab}</text>')
    parts.append(_lines(653, 396, ["Pink = hyalinized PDL", "crest | apex + crest | mid-root"], size=9.5, step=14, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch15_theories():
    parts = [_SVG_OPEN.format(w=820, h=430), '<rect width="820" height="430" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">THEORIES OF TOOTH MOVEMENT (OAS p206-208)</text>']
    titles = ["1. PRESSURE TENSION (Schwarz 1932)", "2. FLUID DYNAMIC (Bien)", "3. BONE BENDING / PIEZO"]
    for i, t in enumerate(titles):
        parts.append(_panel(24 + i * 262, 48, 248, 364, t))
    parts.append(_root_socket(148, 110, h=170, pdl_left=4, pdl_right=18))
    parts.append('<path d="M262 150 L212 150" stroke="#f59e0b" stroke-width="3"/><path d="M206 150 L216 144 L216 156 Z" fill="#f59e0b"/>')
    parts.append('<text x="92" y="318" fill="#fca5a5" font-size="9.5" text-anchor="middle">Pressure</text><text x="200" y="318" fill="#6ee7b7" font-size="9.5" text-anchor="middle">Tension</text>')
    parts.append(_lines(40, 340, ["Pressure side: resorption", "Tension side: deposition", "Oppenheim 1911 first studied"], size=10, step=16))
    cx = 410
    parts.append(f'<rect x="{cx - 70}" y="90" width="40" height="200" fill="#334155" rx="6"/><rect x="{cx - 30}" y="90" width="20" height="200" fill="#0f766e" opacity="0.55"/><rect x="{cx - 10}" y="90" width="70" height="200" fill="#13223e" stroke="#e2e8f0" rx="10"/>')
    parts.append(f'<path d="M{cx - 20} 290 L{cx - 20} 200" stroke="#f87171" stroke-width="3"/><path d="M{cx - 23} 200 L{cx - 17} 200 L{cx - 20} 180 Z" fill="#f87171"/><circle cx="{cx - 20}" cy="160" r="9" fill="none" stroke="#f87171" stroke-width="2.5"/>')
    parts.append(f'<text x="{cx - 4}" y="158" fill="#fca5a5" font-size="9.5">aneurysm</text><text x="{cx - 4}" y="196" fill="#fca5a5" font-size="9.5">stenosis</text>')
    parts.append(f'<path d="M{cx - 20} 120 L{cx - 20} 100" stroke="#38bdf8" stroke-width="2"/><path d="M{cx - 20} 262 L{cx - 20} 284" stroke="#38bdf8" stroke-width="2"/>')
    parts.append(_lines(300, 330, ["Fluid squeezed to cervix and apex:", "'squeeze film effect'", "Low O2, blood gases escape -> resorption"], size=9.5, step=15))
    bx = 672
    parts.append(f'<path d="M{bx - 60} 100 Q{bx + 20} 190 {bx - 60} 280" fill="none" stroke="#e2e8f0" stroke-width="10" opacity="0.5"/>')
    parts.append(f'<text x="{bx - 84}" y="194" fill="#6ee7b7" font-size="18" font-weight="700">-</text><text x="{bx + 10}" y="194" fill="#fca5a5" font-size="18" font-weight="700">+</text>')
    parts.append(f'<text x="{bx - 80}" y="214" fill="#6ee7b7" font-size="9.5">concave</text><text x="{bx + 2}" y="214" fill="#fca5a5" font-size="9.5">convex</text>')
    parts.append(_lines(560, 320, ["Concavity: negative -> deposition", "Convexity: positive -> resorption", "Farrar 1876: bending noted", "Signal decays fast; reverses on release"], size=9.5, step=15))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch15_biochem():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">BIOCHEMICAL CASCADE &amp; OSTEOBLAST HISTOGENESIS (OAS p208-211)</text>',
             _panel(24, 48, 500, 404, "SUMMARY OF BIOCHEMICAL REACTIONS (p211)")]
    boxes = [("Orthodontic force", ""), ("Bio-physical reactions", "bone deformation, PDL compression, tissue injury"),
             ("First messengers", "PTH, prostaglandins, neurotransmitters"), ("Second messengers", "cAMP, cGMP, Ca++"),
             ("+VE resorption cells / -VE deposition cells", ""), ("Bone remodeling", ""), ("Orthodontic tooth movement", "")]
    for i, (a, b) in enumerate(boxes):
        y = 80 + i * 52
        parts.append(f'<rect x="114" y="{y}" width="300" height="38" rx="10" fill="#13223e" stroke="#8b5cf6" stroke-width="1.3"/>')
        parts.append(f'<text x="264" y="{y + 16}" fill="#f8fafc" font-size="10.5" font-weight="700" text-anchor="middle">{a}</text>')
        if b:
            parts.append(f'<text x="264" y="{y + 30}" fill="#94a3b8" font-size="9" text-anchor="middle">{b}</text>')
        if i < len(boxes) - 1:
            parts.append(f'<line x1="264" y1="{y + 38}" x2="264" y2="{y + 52}" stroke="#f59e0b" stroke-width="2"/>')
    parts.append('<path d="M114 151 L70 151 L70 307 L114 307" fill="none" stroke="#38bdf8" stroke-width="1.6"/><text x="62" y="236" fill="#7dd3fc" font-size="9.5" text-anchor="middle" transform="rotate(-90 62 236)">Piezoelectric response</text>')
    parts.append('<path d="M414 151 L470 151 L470 359 L414 359" fill="none" stroke="#f472b6" stroke-width="1.6"/><text x="482" y="256" fill="#f9a8d4" font-size="9.5" text-anchor="middle" transform="rotate(90 482 256)">Inflammation -> collagenase</text>')
    parts.append(_panel(540, 48, 256, 404, "OSTEOBLAST LINE (Fig 5)"))
    steps = ["Paravascular precursor", "Committed osteoprogenitor", "G1 preosteoblast", "G2 preosteoblast", "Osteoblast"]
    notes = ["mitosis + DNA synthesis", "stress / strain", "DNA synthesis", "mitosis", ""]
    for i, (s, n) in enumerate(zip(steps, notes)):
        y = 86 + i * 70
        parts.append(f'<rect x="572" y="{y}" width="192" height="34" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.2"/><text x="668" y="{y + 22}" fill="#f8fafc" font-size="10.5" text-anchor="middle">{s}</text>')
        if n:
            parts.append(f'<line x1="668" y1="{y + 34}" x2="668" y2="{y + 70}" stroke="#34d399" stroke-width="2"/><text x="676" y="{y + 56}" fill="#6ee7b7" font-size="9">{n}</text>')
    parts.append(_lines(668, 436, ["Osteoid -> bundle -> lamellated bone"], size=9.5, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _incisor(x, y, ang=0, colour="#e2e8f0", dash=False, cx=None, cy=None):
    """Upper incisor outline, crown down, root up; rotated ang degrees about (cx, cy)."""
    cx = x if cx is None else cx
    cy = y if cy is None else cy
    d = ' stroke-dasharray="4,3"' if dash else ''
    return (f'<g transform="rotate({ang} {cx} {cy})"><path d="M{x - 6} {y - 110} Q{x} {y - 118} {x + 6} {y - 110} L{x + 16} {y - 20} '
            f'L{x + 22} {y + 30} Q{x + 4} {y + 44} {x - 14} {y + 34} L{x - 16} {y - 20} Z" fill="none" stroke="{colour}" stroke-width="1.8"{d}/></g>')


def _svg_ch16_mechanics():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">COUPLE, CENTRE OF RESISTANCE &amp; MOMENT (OAS p214-215)</text>',
             _panel(24, 48, 250, 384, "1. COUPLE (Fig 1)")]
    parts.append('<rect x="54" y="210" width="190" height="34" fill="#13223e" stroke="#e2e8f0" rx="4"/><circle cx="149" cy="227" r="5" fill="#f87171"/>')
    parts.append('<path d="M209 140 L209 205" stroke="#f59e0b" stroke-width="3"/><path d="M203 196 L209 208 L215 196 Z" fill="#f59e0b"/><text x="209" y="132" fill="#fbbf24" font-size="10.5" text-anchor="middle">50 g</text>')
    parts.append('<path d="M89 314 L89 249" stroke="#f59e0b" stroke-width="3"/><path d="M83 258 L89 246 L95 258 Z" fill="#f59e0b"/><text x="89" y="330" fill="#fbbf24" font-size="10.5" text-anchor="middle">50 g</text>')
    parts.append('<text x="179" y="200" fill="#94a3b8" font-size="9.5" text-anchor="middle">10 mm</text><text x="119" y="262" fill="#94a3b8" font-size="9.5" text-anchor="middle">10 mm</text>')
    parts.append(_lines(149, 370, ["Equal, opposite, parallel,", "non-collinear = PURE ROTATION", "Used to correct rotations"], size=9.8, step=15, anchor="middle"))
    parts.append(_panel(286, 48, 250, 384, "2. CENTRE OF RESISTANCE (Fig 2)"))
    parts.append(_incisor(350, 220) + '<circle cx="349" cy="160" r="6" fill="#f87171"/>')
    parts.append('<line x1="318" y1="200" x2="384" y2="200" stroke="#475569" stroke-dasharray="3,3"/><text x="351" y="290" fill="#94a3b8" font-size="9" text-anchor="middle">alveolar crest dashed</text>')
    parts.append('<path d="M436 120 L446 200 L460 200 L470 140 L480 200 L494 200 L504 120 M430 200 Q470 270 510 200" fill="none" stroke="#e2e8f0" stroke-width="1.8"/><circle cx="470" cy="190" r="6" fill="#f87171"/>')
    parts.append(_lines(411, 330, ["Single root: 1/3 to 1/2 of root", "apical to alveolar crest", "Multi-root: 1-2 mm apical to furcation",
                                   "Longer root: more apical", "Higher crest: more coronal"], size=9.6, step=15, anchor="middle"))
    parts.append(_panel(548, 48, 248, 384, "3. MOMENT (Fig 4)"))
    parts.append(_incisor(640, 230, ang=-20) + '<circle cx="660" cy="170" r="6" fill="#f87171"/>')
    parts.append('<path d="M760 250 L690 250" stroke="#f59e0b" stroke-width="3"/><path d="M698 244 L686 250 L698 256 Z" fill="#f59e0b"/><text x="706" y="242" fill="#fbbf24" font-size="10">100 g</text>')
    parts.append('<line x1="752" y1="172" x2="752" y2="248" stroke="#38bdf8" stroke-dasharray="3,3"/><text x="760" y="214" fill="#7dd3fc" font-size="9.5">10 mm</text>')
    parts.append(_lines(672, 340, ["M = F x perpendicular distance", "100 g x 10 mm = 1000 gm mm", "Unit: gram millimetres"], size=9.8, step=15, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch16_movements():
    parts = [_SVG_OPEN.format(w=820, h=494), '<rect width="820" height="494" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">TYPES OF TOOTH MOVEMENT &amp; TYPES OF FORCE (OAS p216-220)</text>',
             _panel(24, 48, 500, 428, "TOOTH MOVEMENTS (red dot = centre of rotation)")]
    cells = [("Uncontrolled tipping", 15, "cr"), ("Controlled tipping", 12, "apex"), ("Translation", 0, "inf"),
             ("Torquing", -15, "edge"), ("Intrusion", 0, "up"), ("Extrusion", 0, "down")]
    for i, (lab, ang, mode) in enumerate(cells):
        x = 104 + (i % 3) * 160
        y = 205 + (i // 3) * 192
        if mode == "cr":
            pivot = (x, y - 60)
        elif mode == "apex":
            pivot = (x, y - 116)
        elif mode == "edge":
            pivot = (x + 4, y + 40)
        else:
            pivot = (x, y)
        parts.append(_incisor(x, y))
        if mode == "inf":
            parts.append(_incisor(x - 24, y, dash=True, colour="#f87171"))
        elif mode == "up":
            parts.append(_incisor(x, y - 18, dash=True, colour="#f87171"))
        elif mode == "down":
            parts.append(_incisor(x, y + 18, dash=True, colour="#f87171"))
        else:
            parts.append(_incisor(x, y, ang=ang, dash=True, colour="#f87171", cx=pivot[0], cy=pivot[1]))
            parts.append(f'<circle cx="{pivot[0]}" cy="{pivot[1]}" r="4.5" fill="#f87171"/>')
        parts.append(f'<text x="{x}" y="{y + 59}" fill="#cbd5e1" font-size="10.5" text-anchor="middle" stroke="#101a33" stroke-width="4" paint-order="stroke">{lab}</text>')
    parts.append(_panel(540, 48, 256, 428, "FORCE vs DURATION (Fig 7)"))
    ox, oy = 572, 330
    parts.append(f'<line x1="{ox}" y1="{oy}" x2="776" y2="{oy}" stroke="#94a3b8"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="90" stroke="#94a3b8"/>')
    parts.append(f'<text x="674" y="{oy + 18}" fill="#94a3b8" font-size="10" text-anchor="middle">Duration</text><text x="560" y="210" fill="#94a3b8" font-size="10" text-anchor="middle" transform="rotate(-90 560 210)">Force</text>')
    parts.append(f'<path d="M{ox} 120 L620 120 M632 120 L680 120 M692 120 L730 120 M742 120 L770 120" stroke="#f59e0b" stroke-width="2.5"/><text x="672" y="110" fill="#fbbf24" font-size="9.5" text-anchor="middle">Interrupted</text>')
    parts.append(f'<path d="M{ox} 190 Q620 220 770 226" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="730" y="216" fill="#6ee7b7" font-size="9.5" text-anchor="middle">Continuous</text>')
    parts.append(f'<path d="M{ox + 4} 122 Q600 280 700 {oy}" fill="none" stroke="#f472b6" stroke-width="2.5"/><text x="692" y="278" fill="#f9a8d4" font-size="9.5" text-anchor="middle">Intermittent</text>')
    parts.append(_lines(560, 372, ["Continuous: light wire appliance", "Intermittent: removable active plate", "Interrupted: night extra-oral,",
                                   "  200-300 g, 10-14 h a day"], size=9.5, step=15))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch17_sources():
    parts = [_SVG_OPEN.format(w=820, h=440), '<rect width="820" height="440" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">SOURCES OF ANCHORAGE &amp; ROOT FORMS (OAS p221-223)</text>',
             _panel(24, 48, 380, 374, "ROOT CROSS-SECTIONS (p222)")]
    parts.append('<circle cx="94" cy="150" r="32" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>')
    for a in range(0, 360, 45):
        parts.append(f'<line x1="94" y1="150" x2="94" y2="104" stroke="#34d399" stroke-width="1.5" transform="rotate({a} 94 150)"/>')
    parts.append('<ellipse cx="214" cy="150" rx="18" ry="40" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>')
    parts.append('<path d="M214 100 L214 92 M214 200 L214 208" stroke="#34d399" stroke-width="3"/><path d="M180 150 L192 150 M236 150 L248 150" stroke="#f87171" stroke-width="2" stroke-dasharray="3,2"/>')
    parts.append('<path d="M334 112 L370 182 L298 182 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>')
    parts.append(_lines(94, 222, ["ROUND", "Bicuspids, palatal", "root of upper molars", "Resists any direction"], size=9.5, step=14, anchor="middle"))
    parts.append(_lines(214, 222, ["FLAT", "Lower incisors, molars;", "buccal roots upper 6", "Resists mesio-distal"], size=9.5, step=14, anchor="middle"))
    parts.append(_lines(334, 222, ["TRIANGULAR", "Canines, upper", "incisors", "MAXIMUM resistance"], size=9.5, step=14, anchor="middle"))
    parts.append(_lines(44, 312, ["Also: multi-rooted large roots, longer roots, force", "opposite to axial inclination, ankylosed teeth (no PDL)",
                                  "Other intra-oral: alveolar bone, basal bone (palate,", "lingual mandible), musculature (lip bumper)"], size=9.8, step=16))
    parts.append(_panel(420, 48, 376, 374, "EXTRA-ORAL SOURCES (p222-223)"))
    parts.append('<path d="M540 330 Q520 250 548 190 Q560 120 630 100 Q710 96 730 160 Q742 220 716 260 L716 330" fill="none" stroke="#e2e8f0" stroke-width="2"/>')
    parts.append('<path d="M548 190 Q534 214 548 236 Q540 260 556 280 Q546 300 566 312" fill="none" stroke="#e2e8f0" stroke-width="2"/>')
    parts.append('<circle cx="700" cy="120" r="8" fill="#f59e0b"/><text x="786" y="87" fill="#fbbf24" font-size="10" text-anchor="end">Occipital / parietal</text>')
    parts.append('<circle cx="716" cy="300" r="8" fill="#38bdf8"/><text x="728" y="304" fill="#7dd3fc" font-size="10">Cervical</text>')
    parts.append('<circle cx="556" cy="150" r="8" fill="#f472b6"/><circle cx="560" cy="312" r="8" fill="#f472b6"/><text x="462" y="146" fill="#f9a8d4" font-size="10">Forehead</text><text x="482" y="336" fill="#f9a8d4" font-size="10">Chin</text>')
    parts.append(_lines(440, 370, ["Head gear + face bow: restrict maxilla, distalize", "Cervical head gear: back of neck",
                                   "Face mask (reverse headgear): protract maxilla"], size=9.8, step=16))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch17_types():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">TYPES OF ANCHORAGE &amp; ANCHORAGE DEMAND (OAS p223-228)</text>',
             _panel(24, 48, 250, 200, "RECIPROCAL (diastema)")]
    parts.append('<rect x="104" y="110" width="40" height="70" rx="10" fill="#13223e" stroke="#e2e8f0"/><rect x="154" y="110" width="40" height="70" rx="10" fill="#13223e" stroke="#e2e8f0"/>')
    parts.append('<path d="M66 145 L92 145" stroke="#f59e0b" stroke-width="3"/><path d="M100 145 L90 139 L90 151 Z" fill="#f59e0b"/>'
                 '<path d="M232 145 L206 145" stroke="#f59e0b" stroke-width="3"/><path d="M198 145 L208 139 L208 151 Z" fill="#f59e0b"/>')
    parts.append(_lines(149, 210, ["Equal units, opposite directions", "Also crossbite elastics, expansion"], size=9.5, step=14, anchor="middle"))
    parts.append(_panel(286, 48, 250, 200, "BAKER'S (Class II elastics)"))
    parts.append('<path d="M310 120 L512 120" stroke="#e2e8f0" stroke-width="2"/><path d="M310 176 L512 176" stroke="#e2e8f0" stroke-width="2"/>')
    parts.append('<text x="300" y="112" fill="#94a3b8" font-size="9">Upper</text><text x="300" y="194" fill="#94a3b8" font-size="9">Lower</text>')
    parts.append('<line x1="338" y1="120" x2="484" y2="176" stroke="#f472b6" stroke-width="3"/><circle cx="338" cy="120" r="5" fill="#f472b6"/><circle cx="484" cy="176" r="5" fill="#f472b6"/>')
    parts.append(_lines(411, 212, ["Upper anteriors to lower molar", "Class III: upper molar to lower anteriors"], size=9.5, step=14, anchor="middle"))
    parts.append(_panel(548, 48, 248, 200, "TRANSPALATAL ARCH"))
    parts.append('<path d="M592 200 Q600 90 672 82 Q744 90 752 200" fill="none" stroke="#475569" stroke-width="2"/>')
    parts.append('<rect x="588" y="160" width="28" height="30" rx="6" fill="#13223e" stroke="#e2e8f0"/><rect x="728" y="160" width="28" height="30" rx="6" fill="#13223e" stroke="#e2e8f0"/>')
    parts.append('<path d="M616 175 Q672 130 728 175" fill="none" stroke="#38bdf8" stroke-width="2.5"/>')
    parts.append(_lines(672, 226, ["Wire joining upper first molars"], size=9.5, anchor="middle"))
    parts.append(_panel(24, 262, 772, 170, "ANCHORAGE DEMAND: EXTRACTION SPACE LOST BY ANCHOR TEETH (p228)"))
    for i, (lab, frac, col) in enumerate([("MAXIMUM", 0.25, "#34d399"), ("MODERATE", 0.5, "#fbbf24"), ("MINIMUM", 0.8, "#f87171")]):
        x = 60 + i * 250
        parts.append(f'<rect x="{x}" y="310" width="200" height="26" fill="#13223e" stroke="#e2e8f0" rx="4"/>')
        parts.append(f'<rect x="{x}" y="310" width="{200 * frac}" height="26" fill="{col}" opacity="0.6" rx="4"/>')
        for q in (1, 2, 3):
            parts.append(f'<line x1="{x + q * 50}" y1="306" x2="{x + q * 50}" y2="340" stroke="#475569" stroke-dasharray="2,2"/>')
        txt = ["Not more than 1/4", "1/4 to 1/2", "More than 1/2"][i]
        parts.append(f'<text x="{x + 100}" y="300" fill="#f8fafc" font-size="11" font-weight="700" text-anchor="middle">{lab}</text>')
        parts.append(f'<text x="{x + 100}" y="360" fill="#cbd5e1" font-size="10" text-anchor="middle">{txt}</text>')
    parts.append('<text x="410" y="400" fill="#94a3b8" font-size="10" text-anchor="middle">Shaded = space that may be lost by forward (mesial) movement of anchor teeth</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch18_age():
    parts = [_SVG_OPEN.format(w=820, h=440), '<rect width="820" height="440" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">AGE FACTOR: CHILD VERSUS ADULT (OAS p229-232)</text>',
             _panel(24, 48, 376, 350, "CHILD (growing)"), _panel(420, 48, 376, 350, "ADULT (growth ceased)")]
    rows = [("PDL / bone", "Vascular, cellular", "Reduced"), ("Apical foramen", "Wide: less pulpal risk", "Narrow: non-vitality, resorption"),
            ("Bone density", "Lower: faster movement", "Higher: slower movement"), ("Growth", "Present: modify it", "Absent"),
            ("Options", "Growth modulation, eruption", "Tooth movement, surgery"), ("Appliances", "Orthopaedic, myofunctional", "Esthetic, inconspicuous"),
            ("Periodontium", "Involvement less common", "Involved: poor anchorage"), ("Motivation", "Less", "Well motivated")]
    for i, (k, a, b) in enumerate(rows):
        y = 92 + i * 40
        parts.append(f'<text x="44" y="{y}" fill="#94a3b8" font-size="9.5">{k}</text><text x="44" y="{y + 16}" fill="#6ee7b7" font-size="11">{a}</text>')
        parts.append(f'<text x="440" y="{y}" fill="#94a3b8" font-size="9.5">{k}</text><text x="440" y="{y + 16}" fill="#fca5a5" font-size="11">{b}</text>')
    parts.append('<text x="410" y="414" fill="#fbbf24" font-size="10" text-anchor="middle">Transient malocclusions in children (gum pad open bite, spacing, deep bites, flush terminal plane, ugly duckling) need no treatment</text>')
    parts.append('</svg>')
    return "".join(parts)


def _side_molar(x, y, w=46, colour="#e2e8f0", fill="#13223e", dash=False):
    """Side view of a molar: crown top at y, roots below."""
    d = ' stroke-dasharray="4,3"' if dash else ''
    return (f'<path d="M{x} {y + 6} Q{x + w * 0.25} {y - 4} {x + w * 0.5} {y + 5} Q{x + w * 0.75} {y - 4} {x + w} {y + 6} L{x + w - 3} {y + 32} '
            f'L{x + w - 8} {y + 70} L{x + w * 0.56} {y + 40} L{x + w * 0.44} {y + 40} L{x + 8} {y + 70} L{x + 3} {y + 32} Z" fill="{fill}" stroke="{colour}" stroke-width="1.6"{d}/>')


def _side_single(x, y, w=26, colour="#e2e8f0", fill="#13223e", dash=False):
    """Side view of a single-rooted tooth: crown top at y, root below."""
    d = ' stroke-dasharray="4,3"' if dash else ''
    return (f'<path d="M{x} {y + 8} Q{x + w / 2} {y - 8} {x + w} {y + 8} L{x + w - 2} {y + 32} L{x + w / 2 + 3} {y + 74} L{x + w / 2 - 3} {y + 74} L{x + 2} {y + 32} Z" '
            f'fill="{fill}" stroke="{colour}" stroke-width="1.6"{d}/>')


def _svg_ch19_preventive():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">PREVENTIVE ORTHODONTICS: TIMING &amp; KEY PROCEDURES (OAS p233-237)</text>',
             _panel(24, 48, 772, 120, "TIMING DECIDES THE NAME (p233)")]
    parts.append('<line x1="60" y1="112" x2="760" y2="112" stroke="#94a3b8" stroke-width="2"/><line x1="410" y1="80" x2="410" y2="146" stroke="#f59e0b" stroke-width="2" stroke-dasharray="5,3"/>')
    parts.append('<text x="410" y="160" fill="#fbbf24" font-size="10" text-anchor="middle">Signs of malocclusion appear</text>')
    parts.append(_lines(224, 100, ["PREVENTIVE: in anticipation"], colour="#6ee7b7", size=11, anchor="middle"))
    parts.append(_lines(224, 134, ["Supernumerary removed before it displaces teeth"], size=10, anchor="middle"))
    parts.append(_lines(596, 100, ["INTERCEPTIVE: already manifested"], colour="#fca5a5", size=11, anchor="middle"))
    parts.append(_lines(596, 134, ["Supernumerary removed after displacement"], size=10, anchor="middle"))
    parts.append(_panel(24, 182, 250, 250, "CARIES: ARCH LENGTH LOST"))
    parts.append(_side_single(50, 250) + _side_molar(86, 250, 42) + _side_molar(136, 250, 46) + _side_molar(200, 250, 50))
    parts.append('<path d="M116 250 Q136 262 126 286 Q112 274 116 250 Z" fill="#f87171"/><path d="M196 238 L166 238" stroke="#f59e0b" stroke-width="2.5"/><path d="M168 232 L156 238 L168 244 Z" fill="#f59e0b"/>')
    parts.append(_lines(106, 340, ["D"], size=10, anchor="middle") + _lines(159, 340, ["E"], size=10, anchor="middle") + _lines(225, 340, ["6"], size=10, anchor="middle"))
    parts.append(_lines(149, 372, ["Proximal caries of D: E moves mesially", "Restore at once; bitewings to detect"], size=10, anchor="middle"))
    parts.append(_panel(286, 182, 250, 250, "SUBMERGED ANKYLOSED E"))
    parts.append(_side_molar(306, 240, 44) + _side_molar(362, 262, 46, colour="#f87171") + _side_molar(420, 240, 50))
    parts.append(_side_single(372, 340, 26, dash=True))
    parts.append('<line x1="300" y1="240" x2="480" y2="240" stroke="#475569" stroke-dasharray="4,3"/>')
    parts.append(_lines(494, 266, ["Infra-", "occlusion"], size=9, step=12, anchor="middle"))
    parts.append(_lines(440, 366, ["Premolar", "blocked"], size=9.5, step=13))
    parts.append('<text x="411" y="424" fill="#cbd5e1" font-size="9.8" text-anchor="middle">No PDL, no resorption: remove surgically</text>')
    parts.append(_panel(548, 182, 248, 250, "LOCKED FIRST PERMANENT MOLAR"))
    parts.append(_side_molar(590, 240, 50) + f'<g transform="rotate(-14 690 300)">{_side_molar(652, 268, 54, dash=True)}</g>')
    parts.append('<line x1="634" y1="226" x2="634" y2="290" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="5,3"/><text x="634" y="220" fill="#fbbf24" font-size="10" text-anchor="middle">Slice distal of E</text>')
    parts.append(_lines(672, 372, ["Prominent distal bulge of E blocks 6;", "slicing guides its eruption"], size=10, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch19_space_loss():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">EARLY LOSS OF DECIDUOUS SECOND MOLAR &amp; HINRICHSEN CLASSIFICATION (OAS p237-238)</text>',
             _panel(24, 48, 340, 186, "BEFORE LOSS OF E"), _panel(24, 246, 340, 186, "AFTER: 6 DRIFTS MESIALLY")]
    parts.append(_side_single(56, 90) + _side_molar(96, 90, 44) + _side_molar(150, 90, 50) + _side_molar(212, 90, 56) + _side_single(162, 152, 26, dash=True))
    parts.append(_lines(118, 84, ["D"], size=9.5, anchor="middle") + _lines(175, 84, ["E"], size=9.5, anchor="middle") + _lines(240, 84, ["6"], size=9.5, anchor="middle") + _lines(290, 200, ["5 unerupted"], size=9.5, anchor="middle"))
    parts.append(_side_single(56, 288) + _side_molar(96, 288, 44) + f'<g transform="rotate(-12 190 320)">{_side_molar(160, 288, 56, colour="#f87171")}</g>' + _side_single(146, 350, 26, dash=True))
    parts.append('<path d="M266 300 L236 300" stroke="#f59e0b" stroke-width="3"/><path d="M238 293 L225 300 L238 307 Z" fill="#f59e0b"/>')
    parts.append(_lines(282, 366, ["5 impacted or", "deflected"], size=9.8, step=14, anchor="middle"))
    parts.append(_panel(380, 48, 416, 384, "HINRICHSEN (Table 1)"))

    def box(x, y, w, t, col="#8b5cf6"):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="5" fill="#13223e" stroke="{col}" stroke-width="1.4"/>'
                f'<text x="{x + w / 2}" y="{y + 18}" fill="#f8fafc" font-size="10" text-anchor="middle">{t}</text>')
    parts.append('<path d="M588 116 L588 126 M490 126 L700 126 M490 126 L490 138 M700 126 L700 138 M490 166 L490 178 M446 178 L570 178 M446 178 L446 190 M570 178 L570 190 '
                 'M446 218 L446 230 M416 230 L476 230 M416 230 L416 242 M570 218 L570 242 M700 166 L700 190" fill="none" stroke="#64748b" stroke-width="1.4"/>')
    parts.append('<path d="M476 230 L476 306" fill="none" stroke="#64748b" stroke-width="1.4"/>')
    parts.append(box(498, 88, 180, "Space maintainers") + box(440, 138, 100, "1. Fixed") + box(640, 138, 120, "2. Removable"))
    parts.append(box(396, 190, 100, "Class I", "#34d399") + box(512, 190, 116, "Class II cantilever", "#f59e0b") + box(636, 190, 144, "Acrylic partial dentures", "#38bdf8"))
    parts.append(box(390, 242, 76, "Non-funct.") + box(512, 242, 116, "Distal shoe, band+loop", "#f59e0b") + box(432, 306, 88, "Functional"))
    parts.append(_lines(396, 288, ["Bar, loop"], size=9.8) + _lines(432, 352, ["Pontic, lingual arch"], size=9.8))
    parts.append(_lines(588, 390, ["Loss of anteriors: little change. Loss of D: anteriors shift laterally.", "Loss of E: first permanent molar moves mesially."], size=9.8, step=16, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _mini_arch(cx, top, upper, extra, label, sub):
    """Small occlusal view with wire drawing supplied by the caller."""
    cy = top + 128 if upper else top + 22
    out = []
    for side, k, x, y in _arch_teeth(cx, cy, 82, 118, upper):
        if k in (3, 4):
            continue
        r = 7 if k < 3 else 11
        col = "#f59e0b" if k == 5 else "#e2e8f0"
        if k == 6:
            continue
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#13223e" stroke="{col}" stroke-width="1.6"/>')
    out.append(extra)
    out.append(_lines(cx, top + 168, [label], colour="#f8fafc", size=11, anchor="middle"))
    out.append(_lines(cx, top + 184, [sub], size=9.6, anchor="middle"))
    return "".join(out)


def _svg_ch19_fixed():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">FIXED SPACE MAINTAINERS (OAS p241-243)</text>',
             _panel(24, 48, 250, 214, ""), _panel(286, 48, 250, 214, ""), _panel(548, 48, 248, 214, "")]
    # lingual arch (lower), Nance and TPA (upper); banded molars amber
    lx, ly = _tooth_xy(149, 80, 82, 118, -1, 5, upper=False)
    rx, ry = _tooth_xy(149, 80, 82, 118, 1, 5, upper=False)
    parts.append(_mini_arch(149, 58, False, f'<path d="M{lx + 10} {ly} Q98 186 149 186 Q200 186 {rx - 10} {ry}" fill="none" stroke="#38bdf8" stroke-width="2.4"/>', "Lingual arch", "Wire on lingual of 4 lower incisors"))
    lx, ly = _tooth_xy(411, 186, 82, 118, -1, 5)
    rx, ry = _tooth_xy(411, 186, 82, 118, 1, 5)
    parts.append(_mini_arch(411, 58, True, f'<path d="M{lx + 10} {ly} Q366 112 394 102 M{rx - 10} {ry} Q456 112 428 102" fill="none" stroke="#38bdf8" stroke-width="2.4"/><ellipse cx="411" cy="102" rx="22" ry="10" fill="#f472b6" opacity="0.8"/>', "Nance holding arch", "Acrylic button on anterior palate"))
    lx, ly = _tooth_xy(672, 186, 82, 118, -1, 5)
    rx, ry = _tooth_xy(672, 186, 82, 118, 1, 5)
    parts.append(_mini_arch(672, 58, True, f'<path d="M{lx + 10} {ly} L660 {ly} Q660 {ly + 18} 672 {ly + 18} Q684 {ly + 18} 684 {ly} L{rx - 10} {ry}" fill="none" stroke="#38bdf8" stroke-width="2.4"/>', "Transpalatal arch", "Joins first permanent molars"))
    parts.append(_panel(24, 274, 250, 190, "BAND AND LOOP") + _panel(286, 274, 250, 190, "DISTAL SHOE") + _panel(548, 274, 248, 190, "BAND AND BAR"))
    parts.append(_side_single(64, 316) + _side_molar(168, 316, 52) + '<rect x="167" y="328" width="54" height="16" fill="#f59e0b" opacity="0.75"/><path d="M168 332 L96 330 Q88 336 96 342 L168 341" fill="none" stroke="#38bdf8" stroke-width="2.4"/>')
    parts.append(_lines(149, 424, ["Band on tooth distal to space;", "loop touches tooth mesial to it"], size=9.8, step=15, anchor="middle"))
    parts.append(_side_molar(318, 316, 46) + '<rect x="317" y="318" width="48" height="30" rx="4" fill="#f59e0b" opacity="0.75"/><path d="M365 332 L428 332 L428 372" fill="none" stroke="#38bdf8" stroke-width="3"/>' + _side_molar(434, 348, 52, dash=True))
    parts.append('<line x1="300" y1="350" x2="524" y2="350" stroke="#f472b6" stroke-dasharray="3,3"/><text x="516" y="344" fill="#f9a8d4" font-size="9" text-anchor="end">Gingiva</text>')
    parts.append(_lines(411, 436, ["Intra-alveolar: guides the", "unerupted first permanent molar"], size=9.8, step=15, anchor="middle"))
    parts.append(_side_single(588, 316, 30) + _side_molar(712, 316, 52) + '<rect x="587" y="328" width="32" height="16" fill="#f59e0b" opacity="0.75"/><rect x="711" y="328" width="54" height="16" fill="#f59e0b" opacity="0.75"/><rect x="619" y="332" width="92" height="7" fill="#38bdf8"/>')
    parts.append(_lines(672, 424, ["Both abutments banded, joined by", "a bar; with crowns: crown and bar"], size=9.8, step=15, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _quadrant(ox, oy, w, title, foot, out_teeth, gone):
    """One lower buccal quadrant (mesial to the left): erupted row over the unerupted successors."""
    p = [f'<rect x="{ox}" y="{oy}" width="{w}" height="176" fill="#101a33" stroke="#8b5cf6" stroke-width="1.5" rx="8"/>',
         f'<text x="{ox + w / 2}" y="{oy + 20}" fill="#c4b5fd" font-size="11" font-weight="700" text-anchor="middle">{title}</text>']
    row = [("1", 22), ("2", 20), ("C", 24), ("D", 34), ("E", 38), ("6", 44)]
    x = ox + (w - 197) / 2
    for lab, tw in row:
        if lab not in gone:
            red = lab in out_teeth
            p.append(f'<rect x="{x}" y="{oy + 38}" width="{tw}" height="34" rx="8" fill="{"#7f1d1d" if red else "#13223e"}" stroke="{"#f87171" if red else "#e2e8f0"}" stroke-width="1.6"/>'
                     f'<text x="{x + tw / 2}" y="{oy + 60}" fill="#f8fafc" font-size="11" text-anchor="middle">{lab}</text>')
        x += tw + 3
    x0 = ox + (w - 197) / 2 + 48
    for lab, dx in (("3", 0), ("4", 32), ("5", 70)):
        if lab in gone:
            continue
        red = lab in out_teeth
        p.append(f'<rect x="{x0 + dx}" y="{oy + 88}" width="24" height="34" rx="8" fill="{"#7f1d1d" if red else "none"}" stroke="{"#f87171" if red else "#7dd3fc"}" stroke-width="1.6" stroke-dasharray="4,3"/>'
                 f'<text x="{x0 + dx + 12}" y="{oy + 110}" fill="#f8fafc" font-size="11" text-anchor="middle">{lab}</text>')
    p.append(_lines(ox + w / 2, oy + 144, foot, size=9.8, step=15, anchor="middle"))
    return "".join(p)


def _svg_ch20_serial():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">SERIAL EXTRACTION SEQUENCES (OAS p248-251)</text>']
    parts.append(_quadrant(24, 48, 250, "DEWEL 1: extract C", ["8-9 years", "Space to align the incisors"], ["C"], []))
    parts.append(_quadrant(286, 48, 250, "DEWEL 2: extract D", ["A year later", "Speeds eruption of 4"], ["D"], ["C"]))
    parts.append(_quadrant(548, 48, 248, "DEWEL 3: extract erupting 4", ["Permanent canine takes its place", "Modified: enucleate 4 with D"], ["4"], ["C", "D"]))
    parts.append(_quadrant(24, 236, 250, "TWEED 1: extract D", ["Around 8 years"], ["D"], []))
    parts.append(_quadrant(286, 236, 250, "TWEED 2: extract 4 and C", ["Simultaneously", "Nance: similar sequence"], ["4", "C"], ["D"]))
    parts.append(_panel(548, 236, 248, 176, "REQUIREMENTS"))
    parts.append(_lines(566, 282, ["Deficiency not less than 5-7 mm", "Class I skeletal pattern", "Harmonious soft tissues", "Carey (lower), arch perimeter (upper),", "mixed dentition analysis, O.P.G.", "Fixed therapy usually follows"], size=9.8, step=19))
    parts.append('<text x="410" y="436" fill="#94a3b8" font-size="10" text-anchor="middle">Red = tooth extracted at this step. Dashed = unerupted permanent canine and premolars. C, D, E = deciduous canine, first and second molars.</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch20_crossbite_regainer():
    parts = [_SVG_OPEN.format(w=820, h=460), '<rect width="820" height="460" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">ANTERIOR CROSSBITE &amp; SPACE REGAINING (OAS p251-254)</text>',
             _panel(24, 48, 440, 394, "TYPES OF ANTERIOR CROSSBITE"), _panel(480, 48, 316, 394, "GERBER SPACE REGAINER")]
    rows = [("DENTO-ALVEOLAR", "Over-retained deciduous tooth;", "often a single tooth", "Tongue blade, Catalan's,", "double cantilever spring", "#38bdf8"),
            ("FUNCTIONAL", "Occlusal prematurity; pseudo", "Class III, mandible forward", "Eliminate the", "prematurities", "#34d399"),
            ("SKELETAL", "Maxillary deficiency or", "mandibular prognathism", "Myofunctional or", "orthopaedic appliance", "#f59e0b")]
    for i, (n, a, b, c, d, col) in enumerate(rows):
        y = 86 + i * 84
        parts.append(f'<rect x="40" y="{y}" width="196" height="70" rx="6" fill="#13223e" stroke="{col}" stroke-width="1.5"/><rect x="276" y="{y}" width="172" height="70" rx="6" fill="#13223e" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<path d="M238 {y + 35} L264 {y + 35}" stroke="{col}" stroke-width="2.5"/><path d="M262 {y + 29} L274 {y + 35} L262 {y + 41} Z" fill="{col}"/>')
        parts.append(_lines(138, y + 20, [n], colour=col, size=11, anchor="middle") + _lines(138, y + 40, [a, b], size=9.8, step=15, anchor="middle") + _lines(362, y + 32, [c, d], size=10, step=16, anchor="middle"))
    # incisor sketches: upper labial of lower, then upper lingual to lower (labial to the left)
    for x, dx, lab in ((120, -9, "Normal overjet"), (330, 12, "Crossbite")):
        parts.append(f'<path d="M{x + dx - 7} 346 L{x + dx + 7} 346 L{x + dx + 3} 382 L{x + dx - 3} 382 Z" fill="#13223e" stroke="#f472b6" stroke-width="1.8"/>'
                     f'<path d="M{x - 3} 374 L{x + 3} 374 L{x + 7} 408 L{x - 7} 408 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>'
                     f'<text x="{x}" y="426" fill="#cbd5e1" font-size="10" text-anchor="middle">{lab}</text>')
    parts.append(_lines(224, 372, ["Labial is", "to the left;", "upper pink"], colour="#94a3b8", size=9.2, step=13, anchor="middle"))
    # Gerber: premolar at top (mesial), molar at bottom (distal)
    parts.append('<rect x="586" y="86" width="72" height="62" rx="22" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><text x="622" y="122" fill="#f8fafc" font-size="11" text-anchor="middle">Mesial tooth</text>')
    parts.append('<path d="M596 232 L596 152 L648 152 L648 232" fill="none" stroke="#38bdf8" stroke-width="3.5"/>')
    parts.append('<path d="M590 262 L590 206 M602 206 L602 250 L642 250 L642 206 M654 206 L654 262" fill="none" stroke="#cbd5e1" stroke-width="2"/>')
    for sx in (596, 648):
        z = " ".join(f"L{sx + (8 if k % 2 else -8)} {162 + k * 5}" for k in range(9))
        parts.append(f'<path d="M{sx} 158 {z}" fill="none" stroke="#f59e0b" stroke-width="2"/>')
    parts.append('<rect x="572" y="262" width="100" height="84" rx="24" fill="#13223e" stroke="#f59e0b" stroke-width="3"/><text x="622" y="308" fill="#f8fafc" font-size="11" text-anchor="middle">Banded 6</text>')
    parts.append('<path d="M708 252 L708 300" stroke="#f87171" stroke-width="3.5"/><path d="M700 298 L708 314 L716 298 Z" fill="#f87171"/><text x="708" y="332" fill="#fca5a5" font-size="10" text-anchor="middle">Distal</text>')
    parts.append(_lines(676, 160, ["U rod: base on", "mesial tooth"], colour="#7dd3fc", size=9.5, step=13) + _lines(676, 196, ["Open coil spring"], colour="#fbbf24", size=9.5) + _lines(676, 224, ["U tube on 6"], size=9.5))
    parts.append(_lines(638, 372, ["Best before the second molar erupts", "Also: split plate with jack screw,", "finger (cantilever) spring appliance"], size=10, step=17, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch20_skeletal():
    parts = [_SVG_OPEN.format(w=820, h=440), '<rect width="820" height="440" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">SKELETAL INTERCEPTION &amp; SURGICAL EXPOSURE (OAS p254-256)</text>',
             _panel(24, 48, 500, 374, "GROWTH MODULATION (Table 1)"), _panel(540, 48, 256, 212, "SURGICAL EXPOSURE"), _panel(540, 272, 256, 150, "EXERCISE NUMBERS")]
    rows = [("Maxillary prognathism", "Headgear", 0), ("Mandibular retrognathism", "Myofunctional appliance", 0), ("Both", "Myofunctional + headgear", 0),
            ("Mandibular prognathism", "Chin cup", 1), ("Maxillary retrognathism", "Myofunctional + face mask", 1), ("Both", "Face mask + chin cap", 1)]
    for i, (a, b, g) in enumerate(rows):
        y = 104 + i * 48 + g * 26
        col = "#34d399" if g == 0 else "#f59e0b"
        parts.append(f'<rect x="44" y="{y}" width="206" height="36" rx="6" fill="#13223e" stroke="{col}" stroke-width="1.4"/><rect x="298" y="{y}" width="206" height="36" rx="6" fill="#13223e" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<path d="M252 {y + 18} L284 {y + 18}" stroke="{col}" stroke-width="2.5"/><path d="M282 {y + 12} L295 {y + 18} L282 {y + 24} Z" fill="{col}"/>')
        parts.append(f'<text x="147" y="{y + 23}" fill="#f8fafc" font-size="11" text-anchor="middle">{a}</text><text x="401" y="{y + 23}" fill="#f8fafc" font-size="11" text-anchor="middle">{b}</text>')
    parts.append('<text x="44" y="94" fill="#6ee7b7" font-size="11" font-weight="700">SKELETAL CLASS II</text><text x="44" y="264" fill="#fbbf24" font-size="11" font-weight="700">SKELETAL CLASS III</text>')
    parts.append('<path d="M560 112 L626 112 L626 142 L560 142 Z M710 112 L776 112 L776 142 L710 142 Z" fill="#7f1d1d" stroke="#f472b6" stroke-width="1.2"/><path d="M560 142 L626 142 L626 176 L560 176 Z M710 142 L776 142 L776 176 L710 176 Z" fill="#334155" stroke="#94a3b8" stroke-width="1.2"/>')
    parts.append('<path d="M640 150 Q668 122 696 150 L692 176 L674 218 L662 218 L644 176 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><path d="M626 98 L710 98" stroke="#f59e0b" stroke-width="2"/><path d="M626 92 L626 104 M710 92 L710 104" stroke="#f59e0b" stroke-width="2"/>')
    parts.append('<text x="668" y="90" fill="#fbbf24" font-size="9.5" text-anchor="middle">Slightly wider than crown</text><text x="593" y="131" fill="#f9a8d4" font-size="9.5" text-anchor="middle">Gingiva</text><text x="593" y="163" fill="#cbd5e1" font-size="9.5" text-anchor="middle">Bone</text>')
    parts.append('<text x="668" y="244" fill="#cbd5e1" font-size="10" text-anchor="middle">Cement dressing for 2 weeks</text>')
    parts.append(_lines(558, 316, ["Masseter: clench, count to ten", "Button pull: 1 1/2 inch button", "Tug of war: two buttons", "Tongue: 5/16 inch elastics", "Hold pull: stretches lingual frenum"], size=10, step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch21_stripping():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">PROXIMAL STRIPPING, UPRIGHTING &amp; DEROTATION (OAS p257-264)</text>',
             _panel(24, 48, 772, 190, "PROXIMAL STRIPPING OF LOWER INCISORS")]
    for i in range(4):
        x = 60 + i * 62
        parts.append(f'<path d="M{x} 100 L{x + 56} 100 L{x + 46} 170 L{x + 10} 170 Z" fill="#e2e8f0" opacity="0.85"/>'
                     f'<path d="M{x + 10} 110 L{x + 46} 110 L{x + 39} 170 L{x + 17} 170 Z" fill="#b45309"/>')
        parts.append(f'<path d="M{x} 100 L{x + 5} 100 L{x + 14} 170 L{x + 10} 170 Z M{x + 56} 100 L{x + 51} 100 L{x + 42} 170 L{x + 46} 170 Z" fill="#f87171"/>')
    parts.append(_lines(182, 194, ["Red = enamel removed from each proximal surface", "Not more than 50% of enamel thickness"], size=10, step=16, anchor="middle"))
    parts.append(_lines(350, 100, ["Space gained: 0 - 2.5 mm", "Aids: Carey / arch perimeter,", "Bolton, periapical radiograph", "Spread equally over all teeth", "Fluoride programme afterwards"], size=10.5, step=20))
    parts.append(_lines(580, 100, ["Metallic abrasive strips", "Safe sided carborundum discs", "Long thin tapered fissure burs", "Avoid: young patient (large pulp),", "caries susceptible patient"], size=10.5, step=20))
    parts.append(_panel(24, 252, 380, 180, "UPRIGHTING"))
    parts.append(_side_molar(80, 306, 56) + '<path d="M80 294 L136 294 M80 288 L80 300 M136 288 L136 300" stroke="#34d399" stroke-width="2"/>')
    parts.append(f'<g transform="rotate(-28 290 340)">{_side_molar(262, 302, 56, colour="#f87171")}</g><path d="M246 294 L330 294 M246 288 L246 300 M330 288 L330 300" stroke="#f87171" stroke-width="2"/>')
    parts.append(_lines(108, 412, ["Upright: less space"], size=10, anchor="middle") + _lines(290, 412, ["Mesially tipped: more space"], size=10, anchor="middle"))
    parts.append(_panel(416, 252, 380, 180, "DEROTATION"))
    parts.append('<rect x="488" y="316" width="44" height="66" rx="16" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><path d="M488 302 L532 302 M488 296 L488 308 M532 296 L532 308" stroke="#34d399" stroke-width="2"/>')
    parts.append('<rect x="664" y="316" width="44" height="66" rx="16" transform="rotate(62 686 349)" fill="#13223e" stroke="#f87171" stroke-width="1.8"/><path d="M650 302 L722 302 M650 296 L650 308 M722 296 L722 308" stroke="#f87171" stroke-width="2"/>')
    parts.append('<path d="M632 336 Q636 322 648 318" fill="none" stroke="#f59e0b" stroke-width="2.2"/><path d="M740 362 Q736 376 724 380" fill="none" stroke="#f59e0b" stroke-width="2.2"/><path d="M644 312 L656 316 L646 324 Z" fill="#f59e0b"/><path d="M728 374 L716 382 L729 386 Z" fill="#f59e0b"/>')
    parts.append(_lines(510, 412, ["Normal premolar"], size=10, anchor="middle") + _lines(686, 412, ["Rotated: correct with a force couple"], size=10, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _upper_arch(cx, cy, skip=()):
    out = []
    for side, k, x, y in _arch_teeth(cx, cy, 130, 220, True):
        if k in skip:
            continue
        r = 10 if k < 3 else (12 if k < 5 else 15)
        col = "#f59e0b" if k == 5 else "#e2e8f0"
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#13223e" stroke="{col}" stroke-width="1.6"/>')
    return "".join(out)


def _svg_ch21_distalization():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">INTRA-ORAL MOLAR DISTALIZERS (OAS p261-263)</text>',
             _panel(24, 48, 380, 330, "PENDULUM APPLIANCE"), _panel(416, 48, 380, 330, "OPEN COIL SPRING / JONES JIG")]
    for cx in (214, 606):
        parts.append(_upper_arch(cx, 322, skip=(6,)))
        parts.append(f'<ellipse cx="{cx}" cy="176" rx="50" ry="32" fill="#f472b6" opacity="0.65"/><text x="{cx}" y="180" fill="#f8fafc" font-size="10" text-anchor="middle">Nance button</text>')
        for s in (-1, 1):
            x5, y5 = _tooth_xy(cx, 322, 130, 220, s, 5)
            x3, y3 = _tooth_xy(cx, 322, 130, 220, s, 3)
            parts.append(f'<path d="M{x3 - s * 12} {y3} L{cx + s * 48} 172" stroke="#38bdf8" stroke-width="2"/>')
            parts.append(f'<path d="M{x5 + s * 0} {y5 + 22} L{x5} {y5 + 44}" stroke="#f87171" stroke-width="3"/><path d="M{x5 - 6} {y5 + 42} L{x5} {y5 + 54} L{x5 + 6} {y5 + 42} Z" fill="#f87171"/>')
            if cx == 214:
                parts.append(f'<path d="M{cx + s * 14} 206 L{cx + s * 14} 226" stroke="#38bdf8" stroke-width="2.4"/><circle cx="{cx + s * 22}" cy="234" r="9" fill="none" stroke="#38bdf8" stroke-width="2.4"/>'
                             f'<path d="M{cx + s * 30} 238 L{x5 - s * 16} {y5}" stroke="#38bdf8" stroke-width="2.4"/><rect x="{x5 - s * 16 - 5}" y="{y5 - 5}" width="10" height="10" fill="#fbbf24"/>')
            else:
                bx = x5 + s * 20
                z = " ".join(f"L{bx + (6 if j % 2 else -6)} {y3 + 10 + j * (y5 - y3 - 10) / 11:.1f}" for j in range(12))
                parts.append(f'<path d="M{bx} {y3 + 4} {z}" fill="none" stroke="#f59e0b" stroke-width="2"/>')
    parts.append(_lines(214, 270, ["Helix opened, wire", "end in palatal sleeve"], size=9.8, step=14, anchor="middle"))
    parts.append(_lines(606, 262, ["Compressed nickel", "titanium coil between", "anterior segment and molar"], size=9.8, step=14, anchor="middle"))
    parts.append(_panel(24, 390, 772, 74, "ALSO"))
    parts.append(_lines(410, 432, ["Sagittal appliance: split plate + jack screw, one tooth at a time  |  Repelling magnets + Nance holding arch", "Extra-oral: head gear with face bow (co-operation, intermittent). Best before the second molar erupts."], size=10, step=18, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch22_effects():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">RAPID MAXILLARY EXPANSION: TRIANGULAR SPLIT &amp; EFFECTS (OAS p267-268)</text>',
             _panel(24, 48, 250, 280, "OCCLUSAL VIEW"), _panel(286, 48, 250, 280, "FRONTAL VIEW"), _panel(548, 48, 248, 280, "ANCHOR MOLARS")]
    # occlusal: two halves rotated about the posterior end
    for s in (-1, 1):
        g = [f'<path d="M149 88 Q{149 + s * 84} 96 {149 + s * 92} 262 L149 262 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>']
        for k in range(6):
            import math
            a = math.radians(10 + k * 15)
            g.append(f'<circle cx="{149 + s * 76 * math.sin(a):.1f}" cy="{262 - 160 * math.cos(a):.1f}" r="{7 if k < 3 else 9}" fill="#0b1329" stroke="#94a3b8" stroke-width="1.3"/>')
        parts.append(f'<g transform="rotate({s * 7} 149 262)">{"".join(g)}</g>')
    parts.append('<path d="M149 262 L128 90 L170 90 Z" fill="#f59e0b" opacity="0.45"/>')
    parts.append(_lines(149, 288, ["Widest at the incisors,", "narrow posteriorly"], size=10, step=16, anchor="middle"))
    # frontal: halves pivot near the fronto-maxillary suture
    for s in (-1, 1):
        parts.append(f'<g transform="rotate({s * -7} 411 96)"><path d="M{411 + s * 4} 108 L{411 + s * 40} 100 L{411 + s * 62} 150 L{411 + s * 66} 218 L{411 + s * 50} 236 L{411 + s * 40} 212 Q{411 + s * 26} 196 {411 + s * 2} 194 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'
                     f'<rect x="{411 + s * 52 - 9}" y="234" width="18" height="26" rx="4" fill="#0b1329" stroke="#94a3b8" stroke-width="1.4"/></g>')
    parts.append('<path d="M411 96 L396 212 L426 212 Z" fill="#f59e0b" opacity="0.45"/><circle cx="411" cy="92" r="5" fill="#f87171"/><text x="424" y="90" fill="#fca5a5" font-size="9">Fronto-maxillary suture</text>')
    parts.append(_lines(411, 288, ["Widest towards the oral cavity,", "narrow at the nasal aspect"], size=10, step=16, anchor="middle"))
    parts.append(_side_molar(576, 130, 50) + f'<g transform="rotate(16 728 170)">{_side_molar(702, 130, 50, colour="#f87171")}</g>')
    parts.append('<path d="M634 166 L680 166" stroke="#f59e0b" stroke-width="2.5"/><path d="M678 160 L690 166 L678 172 Z" fill="#f59e0b"/>')
    parts.append(_lines(601, 226, ["Before"], size=10, anchor="middle") + _lines(726, 226, ["Buccal tipping"], size=10, anchor="middle"))
    parts.append(_lines(672, 262, ["Limited extrusion as well:", "mandible rotates down and back"], size=10, step=16, anchor="middle"))
    parts.append(_panel(24, 342, 772, 112, "NUMBERS"))
    parts.append(_lines(50, 386, ["Up to 10 mm; 0.2 to 0.5 mm per day", "Diastema = about half the screw opening", "Diastema closes in 3 to 5 months"], size=10.5, step=20))
    parts.append(_lines(430, 386, ["Suture growth: girls to 16, boys to 18 years (Melsen)", "Ossification range 15 - 27 years", "Nasal air flow resistance reduced by 45 - 60%"], size=10.5, step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch22_expanders():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">FIXED RAPID EXPANDERS &amp; EXPANSION SCREW (OAS p269-272)</text>']
    names = [("DERICHSWEILER", "Wire tags into split acrylic"), ("HASS", "1.2 mm wires + split acrylic"), ("ISAACSON", "MINNE coil spring, no acrylic"), ("HYRAX", "Screw with heavy wire arms")]
    for i, (n, sub) in enumerate(names):
        px = 24 + i * 196
        cx = px + 92
        parts.append(_panel(px, 48, 184, 232, n))
        for s, k, x, y in _arch_teeth(cx, 236, 72, 138, True):
            if k == 6:
                continue
            col = "#f59e0b" if k in (3, 5) else "#e2e8f0"
            parts.append(f'<circle cx="{x}" cy="{y}" r="{7 if k < 3 else (8 if k < 5 else 11)}" fill="#13223e" stroke="{col}" stroke-width="1.6"/>')
        x3, y3 = _tooth_xy(cx, 236, 72, 138, 1, 3)
        x5, y5 = _tooth_xy(cx, 236, 72, 138, 1, 5)
        d3, d5, ym = x3 - cx, x5 - cx, (y3 + y5) / 2
        for s in (-1, 1):
            a3, a5 = cx + s * (d3 - 9), cx + s * (d5 - 12)
            if i in (0, 1):
                parts.append(f'<path d="M{cx + s * 3} {ym - 14} L{cx + s * 36} {ym - 32} L{cx + s * 42} {ym + 32} L{cx + s * 3} {ym + 14} Z" fill="#f472b6" opacity="0.6"/>')
            if i == 0:
                parts.append(f'<path d="M{a3} {y3} L{cx + s * 32} {y3 + 8} M{a5} {y5} L{cx + s * 36} {y5 - 6}" stroke="#38bdf8" stroke-width="2.4"/>')
            if i == 1:
                parts.append(f'<path d="M{cx + s * 34} {y3 - 8} L{a3} {y3 - 4} L{a5} {y5 + 4} L{cx + s * 38} {y5 + 8}" fill="none" stroke="#38bdf8" stroke-width="2.2"/>'
                             f'<path d="M{cx + s * (d3 + 10)} {y3} L{cx + s * (d5 + 13)} {y5}" stroke="#38bdf8" stroke-width="2.2"/>')
            if i == 2:
                parts.append(f'<path d="M{a3} {y3 - 4} L{a5} {y5 + 4}" stroke="#38bdf8" stroke-width="4"/>')
            if i == 3:
                parts.append(f'<path d="M{a3} {y3} L{cx + s * 14} {ym - 5} M{a5} {y5} L{cx + s * 14} {ym + 5}" stroke="#38bdf8" stroke-width="2.4"/>')
        if i == 2:
            half = (d3 + d5) / 2 - 12
            n_z = 14
            z = " ".join(f"L{cx - half + 2 * half * j / n_z:.1f} {ym + (6 if j % 2 else -6):.1f}" for j in range(1, n_z))
            parts.append(f'<path d="M{cx - half:.1f} {ym} {z} L{cx + half:.1f} {ym}" fill="none" stroke="#f59e0b" stroke-width="2"/>')
        else:
            parts.append(f'<rect x="{cx - 14}" y="{ym - 9}" width="28" height="18" rx="3" fill="#cbd5e1"/><circle cx="{cx}" cy="{ym}" r="3" fill="#0b1329"/>')
        parts.append(f'<text x="{cx}" y="268" fill="#cbd5e1" font-size="9.8" text-anchor="middle">{sub}</text>')
    parts.append(_panel(24, 294, 300, 190, "EXPANSION SCREW"))
    parts.append('<rect x="62" y="340" width="82" height="50" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><rect x="204" y="340" width="82" height="50" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>')
    parts.append('<path d="M96 365 L252 365" stroke="#94a3b8" stroke-width="8" stroke-dasharray="3,2"/><circle cx="174" cy="365" r="22" fill="#334155" stroke="#f59e0b" stroke-width="2"/><circle cx="174" cy="354" r="3.5" fill="#0b1329"/><circle cx="174" cy="376" r="3.5" fill="#0b1329"/><circle cx="163" cy="365" r="3.5" fill="#0b1329"/><circle cx="185" cy="365" r="3.5" fill="#0b1329"/>')
    parts.append(_lines(174, 420, ["Central bossing with four holes for the key", "One turn = 90 degrees = 0.18 mm", "Opposite threads: both halves move apart"], size=10, step=18, anchor="middle"))
    parts.append(_panel(336, 294, 460, 190, "ACTIVATION &amp; RETENTION"))
    parts.append(_lines(356, 340, ["Timms, up to 15 years: 90 degrees morning and evening", "Timms, over 15 years: 45 degrees 4 times a day", "Zimring and Isaacson, growing: 2 turns/day for 4 - 5 days, then 1/day",
                                   "Adult: 2/day for 2 days, 1/day for 5 - 7 days, then alternate days", "Retain not less than 3 - 6 months (screw locked with cold cure acrylic)", "Key on a string round the wrist"], size=10.2, step=23))
    parts.append('<text x="410" y="290" fill="#94a3b8" font-size="8.5" text-anchor="middle">Amber = banded first premolars and first molars</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch22_slow():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">COFFIN SPRING &amp; QUAD HELIX (OAS p274-275)</text>',
             _panel(24, 48, 380, 300, "COFFIN SPRING (removable)"), _panel(416, 48, 380, 300, "QUAD HELIX (0.038 inch)")]
    for cx in (214, 606):
        parts.append(_upper_arch(cx, 312, skip=(6,)))
    for s in (-1, 1):
        parts.append(f'<path d="M{214 + s * 12} 170 L{214 + s * 60} 158 L{214 + s * 92} 196 L{214 + s * 92} 272 L{214 + s * 12} 286 Z" fill="#f472b6" opacity="0.5"/>')
    parts.append('<path d="M160 214 Q160 172 184 172 Q204 176 196 214 Q184 268 214 270 Q244 268 232 214 Q224 176 244 172 Q268 172 268 214" fill="none" stroke="#38bdf8" stroke-width="3.2"/>')
    parts.append(_lines(214, 322, ["Omega shaped 1.25 mm wire, ends in split acrylic"], size=10, anchor="middle"))
    for s in (-1, 1):
        x5, y5 = _tooth_xy(606, 312, 130, 220, s, 5)
        x3, y3 = _tooth_xy(606, 312, 130, 220, s, 3)
        x2, y2 = _tooth_xy(606, 312, 130, 220, s, 2)
        parts.append(f'<circle cx="{606 + s * 44}" cy="176" r="9" fill="none" stroke="#38bdf8" stroke-width="2.6"/><circle cx="{606 + s * 52}" cy="278" r="9" fill="none" stroke="#38bdf8" stroke-width="2.6"/>')
        parts.append(f'<path d="M{606 + s * 36} 180 L{606 + s * 44} 272" stroke="#38bdf8" stroke-width="2.6"/>')
        parts.append(f'<path d="M{606 + s * 60} 282 L{x5 - s * 16} {y5} L{x3 - s * 14} {y3} L{x2 - s * 12} {y2 + 4}" fill="none" stroke="#fbbf24" stroke-width="2.6"/>')
    parts.append('<path d="M562 168 Q606 150 650 168" fill="none" stroke="#38bdf8" stroke-width="2.6"/>')
    parts.append('<text x="606" y="146" fill="#7dd3fc" font-size="9.8" text-anchor="middle">Anterior bridge</text><text x="606" y="226" fill="#7dd3fc" font-size="9.8" text-anchor="middle">Palatal</text><text x="606" y="239" fill="#7dd3fc" font-size="9.8" text-anchor="middle">bridges</text>')
    parts.append(_lines(606, 322, ["Four helices; yellow = outer arms; amber = molar bands"], size=10, anchor="middle"))
    parts.append(_panel(24, 360, 772, 94, "SLOW versus RAPID (p268, p274)"))
    parts.append(_lines(60, 404, ["Slow: 0.5-1 mm per week  |  2-4 pounds  |  2-5 months  |  mostly dental  |  any age  |  lesser relapse",
                                  "Rapid: 0.2 to 0.5 mm per day  |  10-20 pounds  |  1-2 weeks  |  skeletal  |  before suture fusion  |  more relapse"], size=10.5, step=24))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch23_need():
    parts = [_SVG_OPEN.format(w=820, h=420), '<rect width="820" height="420" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">WHERE TO EXTRACT: ANGLE CLASS I, II AND III (OAS p278-279)</text>']
    data = [("CLASS I", True, True, 0, 0, ["Extract in both arches", "Growth pattern of both jaws maintained"]),
            ("CLASS II", True, False, 16, 0, ["Extract in upper arch only", "Discourages forward growth of maxilla", "Both arches if lower crowding or", "molars not in full Class II"]),
            ("CLASS III", False, True, 0, 16, ["Extract in lower arch, or both arches", "Discourages forward growth of mandible", "Upper alone avoided: may affect", "forward development of maxilla"])]
    for i, (n, up, lo, du, dl, foot) in enumerate(data):
        x = 24 + i * 262
        parts.append(_panel(x, 48, 248, 290, n))
        bx = x + 44
        parts.append(f'<rect x="{bx}" y="86" width="{150 + du}" height="36" rx="5" fill="#7f1d1d" stroke="#f472b6" stroke-width="1.4"/><text x="{bx + 70}" y="109" fill="#f8fafc" font-size="11" text-anchor="middle">Maxilla</text>')
        parts.append(f'<rect x="{bx}" y="206" width="{150 + dl}" height="36" rx="5" fill="#7f1d1d" stroke="#f472b6" stroke-width="1.4"/><text x="{bx + 70}" y="229" fill="#f8fafc" font-size="11" text-anchor="middle">Mandible</text>')
        for y, ext, d, lab in ((126, up, du, "Upper arch"), (166, lo, dl, "Lower arch")):
            parts.append(f'<rect x="{bx}" y="{y}" width="{150 + d}" height="36" rx="5" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/><text x="{bx + 42}" y="{y + 22}" fill="#cbd5e1" font-size="10" text-anchor="middle">{lab}</text>')
            tx = bx + 102
            parts.append(f'<rect x="{tx}" y="{y + 6}" width="24" height="24" rx="7" fill="none" stroke="{"#f87171" if ext else "#34d399"}" stroke-width="1.8"/>')
            if ext:
                parts.append(f'<path d="M{tx + 3} {y + 9} L{tx + 21} {y + 27} M{tx + 21} {y + 9} L{tx + 3} {y + 27}" stroke="#f87171" stroke-width="2.4"/>')
        parts.append(_lines(x + 124, 268, foot, size=10, step=17, anchor="middle"))
    parts.append(_panel(24, 350, 772, 56, ""))
    parts.append(_lines(410, 374, ["Other needs: arch length - tooth material discrepancy; abnormal size or form of teeth; severe skeletal malrelation (with surgery)",
                                   "Controversy: Angle (non-extraction) versus Case (extraction), 1920's; Tweed reintroduced extraction, late 1940's"], size=10.2, step=18, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch23_premolars():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">FIRST versus SECOND PREMOLAR EXTRACTION (OAS p283-284)</text>']
    teeth = [("1", 26), ("2", 24), ("3", 28), ("4", 30), ("5", 30), ("6", 44), ("7", 42)]
    rows = [("4", "FIRST PREMOLAR: posterior anchorage greater", 120, 30, ["Moderate to severe crowding or proclination", "More space for anterior retraction"], 48),
            ("5", "SECOND PREMOLAR: posteriors move forward", 40, 100, ["Mild crowding; 4-5 mm anchorage loss desired", "Open bite: bite deepens. Less anterior retraction"], 244)]
    for gone, title, la, lp, foot, y0 in rows:
        parts.append(_panel(24, y0, 772, 184, title))
        x = 270
        for lab, w in teeth:
            if lab == gone:
                parts.append(f'<rect x="{x}" y="{y0 + 40}" width="{w}" height="42" rx="9" fill="none" stroke="#f87171" stroke-width="1.8" stroke-dasharray="4,3"/><path d="M{x + 5} {y0 + 46} L{x + w - 5} {y0 + 76} M{x + w - 5} {y0 + 46} L{x + 5} {y0 + 76}" stroke="#f87171" stroke-width="2.4"/>')
                gx = x + w / 2
            else:
                parts.append(f'<rect x="{x}" y="{y0 + 40}" width="{w}" height="42" rx="9" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><text x="{x + w / 2}" y="{y0 + 66}" fill="#f8fafc" font-size="12" text-anchor="middle">{lab}</text>')
            x += w + 5
        ya = y0 + 102
        parts.append(f'<path d="M{gx - 14 - la} {ya} L{gx - 16} {ya}" stroke="#34d399" stroke-width="4"/><path d="M{gx - 18} {ya - 7} L{gx - 5} {ya} L{gx - 18} {ya + 7} Z" fill="#34d399"/>')
        parts.append(f'<path d="M{gx + 14 + lp} {ya} L{gx + 16} {ya}" stroke="#f59e0b" stroke-width="4"/><path d="M{gx + 18} {ya - 7} L{gx + 5} {ya} L{gx + 18} {ya + 7} Z" fill="#f59e0b"/>')
        parts.append(f'<text x="236" y="{y0 + 64}" fill="#94a3b8" font-size="10" text-anchor="end">Anterior</text><text x="550" y="{y0 + 64}" fill="#94a3b8" font-size="10">Posterior</text>')
        parts.append(_lines(410, y0 + 140, foot, size=10.5, step=18, anchor="middle"))
    parts.append('<text x="410" y="443" fill="#94a3b8" font-size="9.5" text-anchor="middle">Green = retraction of anteriors. Amber = forward movement of posteriors. Arrow length = relative amount (schematic).</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch23_balance():
    parts = [_SVG_OPEN.format(w=820, h=490), '<rect width="820" height="490" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">BALANCING, COMPENSATING &amp; WILKINSON EXTRACTIONS (OAS p285-286)</text>']

    def arches(cx, gone):
        out = []
        for upper, cy in ((True, 206), (False, 236)):
            for s, k, x, y in _arch_teeth(cx, cy, 84, 116, upper):
                r = 7 if k < 3 else (8 if k < 5 else 10)
                hit = (upper, s, k) in gone
                out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#7f1d1d" if hit else "#13223e"}" stroke="{"#f87171" if hit else "#e2e8f0"}" stroke-width="{2 if hit else 1.4}"/>')
                if hit:
                    out.append(f'<path d="M{x - 6} {y - 6} L{x + 6} {y + 6} M{x + 6} {y - 6} L{x - 6} {y + 6}" stroke="#fca5a5" stroke-width="2.2"/>')
        return "".join(out)
    cols = [("BALANCING", {(True, -1, 3), (True, 1, 3)}, ["Opposite side of the same arch", "Prevents shift of the midline"]),
            ("COMPENSATING", {(True, 1, 3), (False, 1, 3)}, ["Opposite jaw", "Preserves the buccal", "occlusal relationship"]),
            ("WILKINSON", {(True, -1, 5), (True, 1, 5), (False, -1, 5), (False, 1, 5)}, ["All four first permanent molars", "at 8 1/2 - 9 1/2 years", "Limited space, tipping, lost anchorage"])]
    for i, (n, gone, foot) in enumerate(cols):
        x = 24 + i * 262
        parts.append(_panel(x, 48, 248, 380, n))
        parts.append(arches(x + 124, gone))
        parts.append(_lines(x + 124, 384, foot, size=10, step=16, anchor="middle"))
    parts.append('<line x1="148" y1="78" x2="148" y2="206" stroke="#34d399" stroke-width="1.8" stroke-dasharray="5,3"/><text x="148" y="222" fill="#6ee7b7" font-size="9.5" text-anchor="middle">Midline kept</text>')
    parts.append(_lines(410, 450, ["Second molar extraction: third molars upright or not tipped mesially more than 30 degrees.  Third molars give no usable orthodontic space.",
                                   "Driftodontics: spontaneous decrowding of lower anteriors after lower first premolar extraction (p287)."], colour="#94a3b8", size=10, step=18, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch24_tree():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">CLASSIFICATION OF ORTHODONTIC APPLIANCES (OAS p289-293)</text>',
             '<rect x="290" y="48" width="240" height="34" rx="8" fill="#4c1d95" stroke="#a78bfa"/>',
             '<text x="410" y="70" fill="#f8fafc" font-size="12" font-weight="700" text-anchor="middle">Orthodontic appliances</text>',
             '<path d="M410 82 L410 98 M213 112 L213 98 L607 98 L607 112" fill="none" stroke="#a78bfa" stroke-width="1.6"/>']
    groups = [(24, "MECHANICAL: springs, elastics, screws", [("Removable", ["Hawley's with Z springs", "Plate with expansion screw"]), ("Fixed", ["Fixed mechanical appliance", "Hyrax, quad helix"])]),
              (418, "MYOFUNCTIONAL: oro-facial muscle force", [("Removable", ["Activator"]), ("Fixed", ["Herbst appliance", "Jasper jumper"])])]
    for x, title, kids in groups:
        parts.append(_panel(x, 112, 378, 170, title))
        parts.append(f'<path d="M{x + 189} 142 L{x + 189} 154 M{x + 98} 168 L{x + 98} 154 L{x + 280} 154 L{x + 280} 168" fill="none" stroke="#94a3b8" stroke-width="1.4"/>')
        for i, (k, ex) in enumerate(kids):
            bx = x + 12 + i * 182
            parts.append(f'<rect x="{bx}" y="168" width="172" height="96" rx="7" fill="#13223e" stroke="#e2e8f0" stroke-width="1.3"/>')
            parts.append(f'<text x="{bx + 86}" y="190" fill="#fbbf24" font-size="11.5" font-weight="700" text-anchor="middle">{k}</text>')
            parts.append(_lines(bx + 86, 216, ex, size=10.5, step=20, anchor="middle"))
    parts.append(_panel(24, 300, 378, 160, "ACTIVE versus PASSIVE"))
    parts.append(_lines(44, 350, ["Active: exerts force, moves teeth", "Passive: mostly retains moved teeth", "Fixed passive: bonded or banded retainer", "Removable passive: Hawley's retainer"], size=11, step=25))
    parts.append(_panel(418, 300, 378, 160, "IDEAL REQUIREMENTS"))
    parts.append(_lines(438, 350, ["Biologic: desired movement, no pathologic change", "Mechanical: simple, strong, controlled force", "Hygienic: self-cleansing or easy to clean", "Esthetic: as inconspicuous as possible"], size=11, step=25))
    parts.append('</svg>')
    return "".join(parts)


def _front_teeth(cx, y, gap=0):
    """Six upper anterior teeth in front view; returns svg and the x centre of each tooth (3-2-1-1-2-3)."""
    out, xs = [], []
    ws = [30, 26, 36, 36, 26, 30]
    x = cx - sum(ws) / 2 - gap / 2
    for i, w in enumerate(ws):
        if i == 3:
            x += gap
        h = 62 if i in (2, 3) else (54 if i in (1, 4) else 64)
        out.append(f'<path d="M{x + 2} {y + 14} Q{x + w / 2} {y - 10} {x + w - 2} {y + 14} L{x + w - 3} {y + h - 4} Q{x + w / 2} {y + h + 3} {x + 3} {y + h - 4} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
        xs.append(x + w / 2)
        x += w
    return "".join(out), xs


def _svg_ch25_clasps():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">UNDERCUTS &amp; THE ADAMS CLASP (OAS p296-302)</text>',
             _panel(24, 48, 248, 250, "UNDERCUTS OF A MOLAR"), _panel(286, 48, 248, 250, "ADAMS: BUCCAL VIEW"), _panel(548, 48, 248, 250, "ADAMS: OCCLUSAL VIEW")]
    molar = 'M{a} 196 Q{b} 150 {c} 108 Q{d} 96 {e} 108 Q{f} 100 {g} 108 Q{h} 150 {i} 196 Z'
    def m(x):
        return molar.format(a=x + 14, b=x - 6, c=x + 8, d=x + 30, e=x + 50, f=x + 72, g=x + 92, h=x + 106, i=x + 86)
    parts.append(f'<path d="{m(98)}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>')
    parts.append('<path d="M97 150 L108 192 M199 150 L188 192" stroke="#34d399" stroke-width="4"/><path d="M116 199 L180 199" stroke="#f59e0b" stroke-width="4"/>')
    parts.append(_lines(148, 226, ["Green: mesial and distal proximal", "More retention: Adams, Crozat"], colour="#6ee7b7", size=10, step=15, anchor="middle"))
    parts.append(_lines(148, 262, ["Amber: buccal / lingual cervical", "Fully erupted only: C clasp, Jackson's"], colour="#fbbf24", size=10, step=15, anchor="middle"))
    parts.append(f'<path d="{m(360)}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>')
    parts.append('<path d="M352 100 L358 116 L372 182 Q366 192 360 182 L362 160 L374 150 L446 150 L458 160 L460 182 Q454 192 448 182 L462 116 L468 100" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linejoin="round"/>')
    parts.append('<text x="410" y="143" fill="#7dd3fc" font-size="10" text-anchor="middle">Bridge</text><text x="318" y="190" fill="#7dd3fc" font-size="10" text-anchor="middle">Arrowhead</text><text x="502" y="190" fill="#7dd3fc" font-size="10" text-anchor="middle">Arrowhead</text>')
    parts.append(_lines(410, 226, ["0.7 mm hard round stainless steel", "Bridge at the middle third,", "parallel to the occlusal surface", "45 degrees to the long axis"], size=10, step=16, anchor="middle"))
    parts.append('<rect x="626" y="112" width="92" height="82" rx="20" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><path d="M642 152 L702 152 M660 128 L664 178 M688 128 L684 178" stroke="#94a3b8" stroke-width="1.2"/>')
    parts.append('<path d="M668 252 L640 240 L618 196 L618 118 L628 104 L632 90 L712 90 L716 104 L726 118 L726 196 L704 240 L676 252" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linejoin="round"/>')
    parts.append('<text x="672" y="84" fill="#7dd3fc" font-size="10" text-anchor="middle">Bridge stands away from the tooth</text><text x="672" y="224" fill="#7dd3fc" font-size="10" text-anchor="middle">Retentive arms</text><text x="672" y="276" fill="#94a3b8" font-size="10" text-anchor="middle">Arms cross the occlusal embrasures</text>')
    parts.append(_panel(24, 312, 772, 172, "MODIFICATIONS OF THE ADAMS CLASP"))
    mods = [("Single arrowhead", "partially erupted", "last molar"), ("J hook", "elastics", ""), ("Helix", "elastics", ""), ("Added arrowhead", "adjacent tooth,", "more retention"), ("Buccal tube", "face bow -", "head gear"), ("Distal extension", "elastics", ""), ("Incisor / premolar", "one or two", "teeth")]
    for i, (a, b, c) in enumerate(mods):
        x = 36 + i * 108
        parts.append(f'<path d="M{x + 18} 384 L{x + 22} 362 L{x + 30} 356 L{x + 70} 356 L{x + 78} 362 L{x + 82} 384" fill="none" stroke="#38bdf8" stroke-width="2.4"/>')
        if i == 0:
            parts.append(f'<path d="M{x + 72} 356 L{x + 92} 356 L{x + 92} 392" fill="none" stroke="#38bdf8" stroke-width="2.4"/><rect x="{x + 71}" y="358" width="16" height="30" fill="#101a33"/>')
        elif i == 1:
            parts.append(f'<path d="M{x + 50} 356 L{x + 50} 372 Q{x + 50} 380 {x + 42} 374" fill="none" stroke="#fbbf24" stroke-width="2.4"/>')
        elif i == 2:
            parts.append(f'<circle cx="{x + 50}" cy="364" r="7" fill="none" stroke="#fbbf24" stroke-width="2.4"/>')
        elif i == 3:
            parts.append(f'<path d="M{x + 50} 356 Q{x + 30} 400 {x + 2} 388 L{x + 6} 370" fill="none" stroke="#fbbf24" stroke-width="2.4"/>')
        elif i == 4:
            parts.append(f'<rect x="{x + 34}" y="358" width="32" height="10" rx="4" fill="none" stroke="#fbbf24" stroke-width="2.4"/>')
        elif i == 5:
            parts.append(f'<path d="M{x + 82} 380 L{x + 98} 376 Q{x + 104} 370 {x + 98} 366 L{x + 80} 368" fill="none" stroke="#fbbf24" stroke-width="2.4"/>')
        parts.append(f'<text x="{x + 50}" y="424" fill="#f8fafc" font-size="10" font-weight="700" text-anchor="middle">{a}</text>')
        parts.append(_lines(x + 50, 442, [b, c], colour="#94a3b8", size=9.5, step=14, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch25_bows():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">LABIAL BOWS OF REMOVABLE APPLIANCES (OAS p304-307)</text>']
    data = [("SHORT: 0.7 mm", ["Minor overjet, anterior space closure", "Compress U loops: 1 mm palatally"]),
            ("SPLIT", ["Anterior retraction", "Compress U loop 1-2 mm"]),
            ("SPLIT FOR DIASTEMA", ["Arms hook on the distal surface", "of the opposite central incisor"]),
            ("ROBERT'S: 0.5 mm", ["Coil 3 mm mesial to canine, in tubing", "Overjet over 4 mm; adults"]),
            ("MILLS", ["Extensive looping, flexible", "Large overjet"]),
            ("HIGH BOW + APRON SPRING", ["Bow 0.9 mm, apron spring 0.4 mm", "Bend apron spring up to 3 mm"])]
    for i, (n, foot) in enumerate(data):
        x = 24 + (i % 3) * 262
        y = 48 + (i // 3) * 232
        cx = x + 124
        parts.append(_panel(x, y, 248, 218, n))
        t, xs = _front_teeth(cx, y + 92, 12 if i == 2 else 0)
        parts.append(t)
        yb = y + 134
        L, R = xs[0], xs[5]
        loop = lambda c, s: f'M{c - s * 9} {y + 128} L{c - s * 9} {y + 86} Q{c} {y + 70} {c + s * 9} {y + 86} L{c + s * 9} {yb}'
        w = '#38bdf8'
        if i == 0:
            d = [loop(L, 1) + f' L{R - 9} {yb}', loop(R, -1)]
        elif i == 1:
            d = [loop(L, 1) + f' L{xs[2] + 8} {yb}', loop(R, -1) + f' L{xs[3] - 8} {yb}']
        elif i == 2:
            d = [loop(L, 1) + f' L{xs[3] + 18} {yb} L{xs[3] + 18} {yb - 8}', loop(R, -1) + f' M{R - 9} {yb + 6} L{xs[2] - 18} {yb + 6} L{xs[2] - 18} {yb - 4} M{R - 9} {yb} L{R - 9} {yb + 6}']
        elif i == 3:
            d = [f'M{L - 14} {y + 134} L{L - 1} {y + 80}', f'M{R + 14} {y + 134} L{R + 1} {y + 80}', f'M{L + 8} {y + 80} L{L + 14} {yb} L{R - 14} {yb} L{R - 8} {y + 80}']
            for c, s in ((L, 1), (R, -1)):
                parts.append(f'<path d="M{c - s * 13} {y + 128} L{c - s * 4} {y + 92}" stroke="#fbbf24" stroke-width="6"/><circle cx="{c + s * 3}" cy="{y + 76}" r="7" fill="none" stroke="{w}" stroke-width="2.4"/>')
        elif i == 4:
            d = [f'M{c - s * 14} {y + 130} L{c - s * 14} {y + 80} L{c + s * 48} {y + 80} L{c + s * 48} {y + 106} L{c + s * 14} {y + 106} L{c + s * 14} {yb}' for c, s in ((L, 1), (R, -1))] + [f'M{L + 14} {yb} L{R - 14} {yb}']
        else:
            d = [f'M{L - 14} {y + 134} L{L - 10} {y + 62} L{R + 10} {y + 62} L{R + 14} {y + 134}']
            parts.append(f'<path d="M{xs[2] - 14} {y + 62} L{xs[2] - 14} {yb} L{xs[3] + 14} {yb} L{xs[3] + 14} {y + 62}" fill="none" stroke="#fbbf24" stroke-width="2"/>')
        parts.append("".join(f'<path d="{k}" fill="none" stroke="{w}" stroke-width="{3.4 if i == 5 else 2.4}" stroke-linejoin="round"/>' for k in d))
        parts.append(_lines(cx, y + 184, foot, size=10, step=17, anchor="middle"))
    parts.append('<text x="410" y="508" fill="#94a3b8" font-size="9.5" text-anchor="middle">Yellow = supporting tubing (Robert\'s) or apron spring. Fitted labial bow follows the tooth contours and is used only as a retainer.</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch25_springs():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">SPRINGS &amp; CANINE RETRACTORS (OAS p307-312)</text>']
    names = [("FINGER SPRING (0.5 or 0.6 mm)", ["Mesio-distal movement", "Up to 3 mm; half with 0.6 mm wire"]),
             ("Z SPRING (0.5 mm)", ["Labial movement, minor rotation", "Open helices 2-3 mm"]),
             ("T SPRING (0.5 mm)", ["Buccal movement of premolars", "Pull the T towards the tooth"]),
             ("U LOOP RETRACTOR (0.6 or 0.7 mm)", ["Retraction of 1-2 mm only", "Close loop 1-2 mm"]),
             ("BUCCAL RETRACTOR, SUPPORTED", ["0.5 mm in tubing (0.7 mm: no tubing)", "Buccal or high canines"]),
             ("DESIGN RULE", [])]
    for i, (n, foot) in enumerate(names):
        x = 24 + (i % 3) * 262
        y = 48 + (i // 3) * 232
        c = x + 124
        parts.append(_panel(x, y, 248, 218, n))
        if i == 0:
            parts.append(f'<path d="M{c - 26} {y + 44} L{c + 14} {y + 44} L{c + 8} {y + 86} Q{c - 6} {y + 98} {c - 20} {y + 86} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
            parts.append(f'<path d="M{c + 6} {y + 62} L{c + 18} {y + 62} L{c + 34} {y + 132}" fill="none" stroke="#38bdf8" stroke-width="2.6"/><circle cx="{c + 28}" cy="{y + 138}" r="8" fill="none" stroke="#38bdf8" stroke-width="2.6"/><path d="M{c + 26} {y + 146} L{c + 32} {y + 158} L{c + 24} {y + 162}" fill="none" stroke="#38bdf8" stroke-width="2.6"/>')
            parts.append(f'<path d="M{c - 34} {y + 66} L{c - 62} {y + 66}" stroke="#34d399" stroke-width="3"/><path d="M{c - 60} {y + 60} L{c - 72} {y + 66} L{c - 60} {y + 72} Z" fill="#34d399"/>')
            parts.append(f'<text x="{c + 31}" y="{y + 92}" fill="#7dd3fc" font-size="9">Active arm 12-15 mm</text><text x="{c + 14}" y="{y + 141}" fill="#7dd3fc" font-size="9.5" text-anchor="end">Helix 3 mm</text><text x="{c + 40}" y="{y + 160}" fill="#7dd3fc" font-size="9.5">Retentive 4-5 mm</text>')
        elif i == 1:
            parts.append(f'<path d="M{c - 32} {y + 50} L{c + 32} {y + 50} L{c + 22} {y + 94} Q{c} {y + 106} {c - 22} {y + 94} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
            parts.append(f'<path d="M{c + 24} {y + 88} L{c - 20} {y + 88} M{c - 20} {y + 100} L{c + 22} {y + 112} M{c + 22} {y + 124} L{c - 4} {y + 126} L{c - 4} {y + 162}" fill="none" stroke="#38bdf8" stroke-width="2.6"/><circle cx="{c - 22}" cy="{y + 94}" r="6" fill="none" stroke="#38bdf8" stroke-width="2.6"/><circle cx="{c + 24}" cy="{y + 118}" r="6" fill="none" stroke="#38bdf8" stroke-width="2.6"/>')
            parts.append(f'<text x="{c + 4}" y="{y + 156}" fill="#7dd3fc" font-size="9.5">Retentive arm 10-12 mm</text><text x="{c + 38}" y="{y + 108}" fill="#7dd3fc" font-size="9.5">Two small coils</text>')
        elif i == 2:
            parts.append(f'<path d="M{c - 26} {y + 48} Q{c} {y + 36} {c + 26} {y + 48} L{c + 18} {y + 90} Q{c} {y + 100} {c - 18} {y + 90} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
            parts.append(f'<path d="M{c - 30} {y + 164} Q{c - 6} {y + 162} {c - 6} {y + 146} Q{c - 28} {y + 128} {c - 6} {y + 118} L{c - 6} {y + 82} L{c - 18} {y + 72} L{c + 18} {y + 72} L{c + 6} {y + 82} L{c + 6} {y + 118} Q{c + 28} {y + 128} {c + 6} {y + 146} Q{c + 6} {y + 162} {c + 30} {y + 164}" fill="none" stroke="#38bdf8" stroke-width="2.6"/>')
            parts.append(f'<text x="{c + 30}" y="{y + 78}" fill="#7dd3fc" font-size="9.5">Head of T</text><text x="{c + 30}" y="{y + 134}" fill="#7dd3fc" font-size="9.5">Loops</text><text x="{c + 36}" y="{y + 166}" fill="#7dd3fc" font-size="9.5">Ends in acrylic</text>')
        elif i in (3, 4):
            yt = y + 96
            for k, (lab, w) in enumerate((("5", 34), ("", 30), ("3", 32), ("2", 24))):
                tx = c - 78 + [0, 40, 76, 114][k]
                if lab:
                    parts.append(f'<path d="M{tx} {yt + 10} Q{tx + w / 2} {yt - 12} {tx + w} {yt + 10} L{tx + w - 4} {yt + 58} Q{tx + w / 2} {yt + 66} {tx + 4} {yt + 58} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><text x="{tx + w / 2}" y="{yt + 48}" fill="#cbd5e1" font-size="11" text-anchor="middle">{lab}</text>')
            if i == 3:
                parts.append(f'<path d="M{c - 42} {yt + 60} L{c - 40} {yt - 14} Q{c - 22} {yt - 38} {c - 6} {yt - 14} L{c - 4} {yt + 26} L{c + 34} {yt + 26}" fill="none" stroke="#38bdf8" stroke-width="2.6"/>')
                parts.append(f'<text x="{c - 22}" y="{y + 54}" fill="#7dd3fc" font-size="9.5" text-anchor="middle">U loop</text>')
            else:
                parts.append(f'<path d="M{c - 42} {yt + 60} L{c - 22} {yt - 22} M{c - 8} {yt - 22} L{c + 8} {yt + 28} L{c + 34} {yt + 28}" fill="none" stroke="#38bdf8" stroke-width="2.6"/><circle cx="{c - 15}" cy="{yt - 26}" r="8" fill="none" stroke="#38bdf8" stroke-width="2.6"/><path d="M{c - 38} {yt + 44} L{c - 26} {yt - 6}" stroke="#fbbf24" stroke-width="6"/>')
                parts.append(f'<text x="{c + 2}" y="{y + 70}" fill="#7dd3fc" font-size="9.5">Coil 3 mm, distal to 3</text><text x="{c - 46}" y="{y + 92}" fill="#fbbf24" font-size="9.5" text-anchor="end">Tubing</text>')
        else:
            parts.append(f'<text x="{c - 22}" y="{y + 78}" fill="#f8fafc" font-size="20" font-weight="700" text-anchor="middle">F =</text><text x="{c + 20}" y="{y + 66}" fill="#fbbf24" font-size="18" text-anchor="middle">D</text><text x="{c + 32}" y="{y + 58}" fill="#fbbf24" font-size="11">4</text><path d="M{c + 6} {y + 74} L{c + 42} {y + 74}" stroke="#f8fafc" stroke-width="1.6"/><text x="{c + 20}" y="{y + 94}" fill="#34d399" font-size="18" text-anchor="middle">L</text><text x="{c + 32}" y="{y + 86}" fill="#34d399" font-size="11">3</text>')
            parts.append(_lines(c, y + 122, ["Double the diameter: force x 16", "Double the length: force reduced 8 times", "Helix or loop = more length", "About 20 gm/cm2 of root area"], size=10.5, step=21, anchor="middle"))
        parts.append(_lines(c, y + 188, foot, size=10, step=16, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch25_baseplate():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">BITE PLANES &amp; SCREW PLATES (OAS p312-317)</text>',
             _panel(24, 48, 380, 200, "ANTERIOR BITE PLANE: DEEP BITE"), _panel(416, 48, 380, 200, "POSTERIOR BITE PLANE: CROSSBITE")]
    parts.append('<path d="M96 96 L112 156 L126 152 L122 96 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M126 112 Q170 84 330 88 L330 98 Q190 96 166 134 L164 156 L128 156 Z" fill="#f472b6" opacity="0.65"/><path d="M134 158 L148 158 L156 212 L138 212 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
    parts.append('<rect x="262" y="104" width="50" height="40" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><rect x="256" y="166" width="50" height="40" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
    parts.append('<text x="222" y="158" fill="#6ee7b7" font-size="10" text-anchor="middle">Posteriors</text><text x="222" y="171" fill="#6ee7b7" font-size="10" text-anchor="middle">erupt</text><text x="214" y="232" fill="#cbd5e1" font-size="10" text-anchor="middle">Plate thickened behind the maxillary anteriors</text>')
    for s in (-1, 1):
        x = 606 + s * 110
        parts.append(f'<rect x="{x - 26}" y="100" width="52" height="42" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><rect x="{x - 26}" y="156" width="52" height="42" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
    parts.append('<path d="M470 142 L522 142 L526 116 Q606 58 686 116 L690 142 L742 142 L742 154 L678 154 L676 122 Q606 72 536 122 L534 154 L470 154 Z" fill="#f472b6" opacity="0.65"/>')
    parts.append('<text x="606" y="150" fill="#cbd5e1" font-size="10" text-anchor="middle">Frontal section</text><text x="606" y="232" fill="#cbd5e1" font-size="10" text-anchor="middle">Plate extended over the occlusal surfaces; interference removed</text>')
    titles = [("EXPANSION OF ARCH", 0), ("LABIAL MOVEMENT", 1), ("DISTAL MOVEMENT", 2)]
    for t, i in titles:
        x = 24 + i * 262
        cx = x + 124
        parts.append(_panel(x, 262, 248, 176, t))
        parts.append(f'<path d="M{cx - 62} 420 L{cx - 58} 346 Q{cx - 44} 298 {cx} 296 Q{cx + 44} 298 {cx + 58} 346 L{cx + 62} 420 Z" fill="#f472b6" opacity="0.45" stroke="#f9a8d4" stroke-width="1.4"/>')
        if i == 0:
            parts.append(f'<path d="M{cx} 296 L{cx} 420" stroke="#0b1329" stroke-width="4"/><rect x="{cx - 14}" y="350" width="28" height="14" rx="3" fill="#cbd5e1"/><path d="M{cx - 72} 370 L{cx - 92} 370 M{cx + 72} 370 L{cx + 92} 370" stroke="#34d399" stroke-width="3"/><path d="M{cx - 90} 364 L{cx - 102} 370 L{cx - 90} 376 Z M{cx + 90} 364 L{cx + 102} 370 L{cx + 90} 376 Z" fill="#34d399"/>')
        elif i == 1:
            parts.append(f'<path d="M{cx - 34} 306 L{cx - 34} 340 L{cx + 34} 340 L{cx + 34} 306" fill="none" stroke="#0b1329" stroke-width="4"/><rect x="{cx - 7}" y="326" width="14" height="28" rx="3" fill="#cbd5e1"/><path d="M{cx} 322 L{cx} 304" stroke="#34d399" stroke-width="3"/><path d="M{cx - 6} 308 L{cx} 297 L{cx + 6} 308 Z" fill="#34d399"/>')
        else:
            parts.append(f'<path d="M{cx + 20} 420 L{cx + 20} 366 L{cx + 60} 366" fill="none" stroke="#0b1329" stroke-width="4"/><rect x="{cx + 32}" y="352" width="14" height="28" rx="3" fill="#cbd5e1"/><path d="M{cx + 74} 370 L{cx + 74} 400" stroke="#34d399" stroke-width="3"/><path d="M{cx + 68} 398 L{cx + 74} 410 L{cx + 80} 398 Z" fill="#34d399"/>')
    parts.append(_lines(410, 462, ["Base plate 1.5 - 2 mm thick; maxillary plate covers the palate till the distal of the first molar; mandibular plate shallow but thicker.",
                                   "Grey = screw across the acrylic split, turned by the patient with a key. Green = direction of movement (schematic)."], size=10, step=18, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _side_incisor(x, y, ang=0, dash=False, colour="#e2e8f0", px=0, py=0):
    """Upper incisor in side view, apex up, about 118 units tall; rotated about (x + px, y + py)."""
    d = f'M{x} {y - 58} Q{x + 12} {y - 40} {x + 15} {y + 10} Q{x + 22} {y + 34} {x + 6} {y + 60} Q{x - 6} {y + 40} {x - 14} {y + 18} L{x - 8} {y - 30} Q{x - 6} {y - 56} {x} {y - 58} Z M{x - 14} {y + 18} Q{x + 2} {y + 14} {x + 15} {y + 10}'
    extra = ' stroke-dasharray="4,3"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="1.8"{extra} transform="rotate({ang} {x + px} {y + py})"/>'


def _svg_ch26_movements():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">TOOTH MOVEMENTS WITH FIXED APPLIANCES (OAS p319-321)</text>']
    data = [("TIPPING", "Single force on the crown; apex moves opposite"), ("BODILY MOVEMENT", "Crown and root move equally"), ("TORQUING", "Root moves labially or lingually"),
            ("INTRUSION", "Vertical, along the long axis"), ("EXTRUSION", "Vertical, along the long axis"), ("UPRIGHTING", "Root moves mesio-distally")]
    new = "#fbbf24"
    for i, (n, foot) in enumerate(data):
        x = 24 + (i % 3) * 262
        y = 48 + (i // 3) * 214
        c, m = x + 124, y + 104
        parts.append(_panel(x, y, 248, 200, n))
        if i == 0:
            parts.append(_side_incisor(c + 10, m) + _side_incisor(c + 10, m, 24, True, new, 0, -40))
            parts.append(f'<path d="M{c + 74} {m + 40} L{c + 44} {m + 40}" stroke="#34d399" stroke-width="3"/><path d="M{c + 46} {m + 34} L{c + 34} {m + 40} L{c + 46} {m + 46} Z" fill="#34d399"/>')
        elif i == 1:
            parts.append(_side_incisor(c + 28, m) + _side_incisor(c - 20, m, 0, True, new))
            parts.append(f'<path d="M{c + 82} {m} L{c + 60} {m}" stroke="#34d399" stroke-width="3"/><path d="M{c + 62} {m - 6} L{c + 50} {m} L{c + 62} {m + 6} Z" fill="#34d399"/>')
        elif i == 2:
            parts.append(_side_incisor(c + 6, m) + _side_incisor(c + 6, m, -24, True, new, 6, 50))
            parts.append(f'<path d="M{c + 4} {m - 66} Q{c - 18} {m - 74} {c - 34} {m - 62}" fill="none" stroke="#34d399" stroke-width="3"/><path d="M{c - 30} {m - 70} L{c - 42} {m - 56} L{c - 26} {m - 56} Z" fill="#34d399"/>')
        elif i in (3, 4):
            s = -1 if i == 3 else 1
            parts.append(_side_incisor(c, m) + _side_incisor(c, m + 12 * s, 0, True, new))
            parts.append(f'<path d="M{c + 50} {m - 16 * s} L{c + 50} {m + 14 * s}" stroke="#34d399" stroke-width="3"/><path d="M{c + 44} {m + 12 * s} L{c + 50} {m + 24 * s} L{c + 56} {m + 12 * s} Z" fill="#34d399"/>')
        else:
            t = f'M{c} {m - 58} Q{c + 10} {m - 20} {c + 15} {m + 14} L{c + 18} {m + 52} Q{c} {m + 60} {c - 18} {m + 52} L{c - 15} {m + 14} Q{c - 10} {m - 20} {c} {m - 58} Z M{c - 15} {m + 14} Q{c} {m + 2} {c + 15} {m + 14}'
            parts.append(f'<path d="{t}" fill="none" stroke="#e2e8f0" stroke-width="1.8" transform="rotate(20 {c} {m + 40})"/><path d="{t}" fill="none" stroke="{new}" stroke-width="1.8" stroke-dasharray="4,3"/>')
            parts.append(f'<path d="M{c + 40} {m - 60} Q{c + 26} {m - 70} {c + 14} {m - 66}" fill="none" stroke="#34d399" stroke-width="3"/><path d="M{c + 17} {m - 73} L{c + 4} {m - 64} L{c + 18} {m - 59} Z" fill="#34d399"/>')
        parts.append(f'<text x="{c}" y="{y + 188}" fill="#cbd5e1" font-size="10" text-anchor="middle">{foot}</text>')
    parts.append(_lines(410, 488, ["White = original position. Amber dashed = after movement. Green = direction of movement.",
                                   "Bonding: 30-50% phosphoric acid, 45-60 seconds, depth 20-25 microns (Buonocore, 1955). Banding: separate for 24 hours or more."], size=10, step=18, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch26_brackets():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">BRACKETS &amp; ATTACHMENTS (OAS p327-331)</text>',
             _panel(24, 48, 248, 250, "EDGEWISE BRACKET"), _panel(286, 48, 248, 250, "RIBBON ARCH BRACKET"), _panel(548, 48, 248, 250, "BUCCAL TUBE (TRIPLE)")]
    parts.append('<rect x="92" y="96" width="112" height="104" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><rect x="92" y="138" width="112" height="20" fill="#0b1329" stroke="#e2e8f0" stroke-width="1.4"/><rect x="46" y="141" width="204" height="14" fill="#f59e0b"/><path d="M108 88 L108 96 M188 88 L188 96 M108 200 L108 208 M188 200 L188 208" stroke="#e2e8f0" stroke-width="8"/>')
    parts.append(_lines(148, 236, ["Horizontal slot facing labially", "Rectangular wire; held by ligature", "Tipping not permitted"], size=10, step=18, anchor="middle"))
    parts.append('<rect x="372" y="92" width="76" height="112" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><rect x="398" y="92" width="24" height="112" fill="#0b1329" stroke="#e2e8f0" stroke-width="1.4"/><path d="M308 150 L512 150" stroke="#f59e0b" stroke-width="6"/><path d="M410 84 L410 210 L418 216" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="410" cy="82" r="5" fill="#34d399"/><text x="428" y="86" fill="#6ee7b7" font-size="10">Brass lock pin</text>')
    parts.append(_lines(410, 236, ["Vertical slot, occlusal or gingival", "Round wire; labio-lingual and", "mesio-distal tipping (Begg)"], size=10, step=18, anchor="middle"))
    parts.append('<rect x="598" y="190" width="150" height="10" rx="4" fill="#94a3b8"/><rect x="604" y="152" width="60" height="38" rx="4" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><rect x="612" y="164" width="16" height="14" fill="#0b1329" stroke="#fbbf24" stroke-width="1.6"/><rect x="638" y="164" width="16" height="14" fill="#0b1329" stroke="#fbbf24" stroke-width="1.6"/><circle cx="700" cy="150" r="36" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><circle cx="700" cy="150" r="18" fill="#0b1329" stroke="#34d399" stroke-width="2"/>')
    parts.append('<text x="634" y="142" fill="#fbbf24" font-size="10" text-anchor="middle">Arch wires</text><text x="700" y="104" fill="#6ee7b7" font-size="10" text-anchor="middle">Face bow</text>')
    parts.append(_lines(672, 236, ["Molars; weldable or bondable", "Round or rectangular", "Single, double or triple"], size=10, step=18, anchor="middle"))
    parts.append(_panel(24, 312, 378, 152, "BRACKET MATERIALS"))
    parts.append(_lines(44, 358, ["Metal: least friction; can corrode; not esthetic", "Ceramic: aluminum or zirconium oxide; brittle, bulky", "Plastic: polycarbonate; discolors, slot distorts,", "very high friction"], size=10.5, step=23))
    parts.append(_panel(418, 312, 378, 152, "BAND SIZES (inches): THICKNESS x WIDTH"))
    parts.append(_lines(438, 358, ["Incisor 0.003 x 0.125", "Canine 0.003 x 0.150", "Premolar 0.004 x 0.150", "Molar 0.005 or 0.006 x 0.180"], size=10.5, step=23))
    parts.append(_lines(620, 358, ["Ligature wire 0.009 to 0.011", "Lingual attachments: button,", "cleat, eyelet, ball end hook"], colour="#94a3b8", size=10, step=23))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch26_elastics():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">ELASTICS &amp; COIL SPRINGS (OAS p333-336)</text>']
    names = [("CLASS I ELASTIC (intra-arch)", "Space closure and retraction"), ("CLASS II ELASTIC", "Lower molar to upper anteriors"), ("CLASS III ELASTIC", "Upper molar to lower anteriors")]
    widths = [40, 26, 26, 28, 22, 24]
    for i, (n, foot) in enumerate(names):
        x = 24 + i * 262
        parts.append(_panel(x, 48, 248, 210, n))
        pos = []
        tx = x + 24
        for w in widths:
            pos.append(tx + w / 2)
            for yy in (88, 150):
                parts.append(f'<rect x="{tx}" y="{yy}" width="{w}" height="44" rx="8" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/><rect x="{tx + w / 2 - 5}" y="{yy + 17}" width="10" height="10" fill="#94a3b8"/>')
            tx += w + 6
        parts.append(f'<path d="M{x + 20} 110 L{tx} 110 M{x + 20} 172 L{tx} 172" stroke="#94a3b8" stroke-width="1.6"/>')
        a, b = pos[0], pos[3]
        segs = [((a, 110, b, 110), (a, 172, b, 172)), ((a, 172, b, 110),), ((a, 110, b, 172),)][i]
        for x1, y1, x2, y2 in segs:
            parts.append(f'<path d="M{x1} {y1 - 4} L{x2} {y2 - 4} M{x1} {y1 + 4} L{x2} {y2 + 4}" stroke="#f472b6" stroke-width="2.6"/>')
        parts.append(f'<text x="{x + 24}" y="216" fill="#94a3b8" font-size="9.5">Molar</text><text x="{x + 224}" y="216" fill="#94a3b8" font-size="9.5" text-anchor="end">Anterior</text><text x="{x + 124}" y="240" fill="#cbd5e1" font-size="10.5" text-anchor="middle">{foot}</text>')
    parts.append(_panel(24, 272, 248, 176, "BOX ELASTIC") + _panel(286, 272, 248, 176, "CROSSBITE ELASTIC") + _panel(548, 272, 248, 176, "COIL SPRINGS"))
    for k in range(6):
        parts.append(f'<rect x="{62 + k * 29}" y="{308 - (2 if k in (2, 3) else 0)}" width="26" height="34" rx="7" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/><rect x="{62 + k * 29}" y="372" width="26" height="34" rx="7" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
    parts.append('<rect x="74" y="324" width="148" height="66" fill="none" stroke="#f472b6" stroke-width="2.6"/><text x="148" y="432" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Anterior open bite: forced eruption</text>')
    parts.append('<rect x="394" y="306" width="56" height="42" rx="9" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><rect x="370" y="364" width="56" height="42" rx="9" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M450 322 Q462 356 412 356 Q354 356 370 392" fill="none" stroke="#f472b6" stroke-width="2.8"/><text x="468" y="318" fill="#7dd3fc" font-size="9.5">Palatal</text><text x="360" y="386" fill="#7dd3fc" font-size="9.5" text-anchor="end">Buccal</text><text x="410" y="432" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Through the bite, molar crossbite</text>')
    for yy, lab, n, d1 in ((308, "Open coil: compressed, opens space", 9, 1), (364, "Closed coil: stretched, closes space", 18, -1)):
        parts.append(f'<rect x="586" y="{yy}" width="28" height="32" rx="7" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/><rect x="730" y="{yy}" width="28" height="32" rx="7" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
        step = 116 / n
        parts.append("".join(f'<path d="M{614 + j * step:.1f} {yy + 24} L{614 + (j + 0.5) * step:.1f} {yy + 8} L{614 + (j + 1) * step:.1f} {yy + 24}" fill="none" stroke="#38bdf8" stroke-width="1.8"/>' for j in range(n)))
        for s, ax in ((-1, 574), (1, 770)):
            t = s * d1
            parts.append(f'<path d="M{ax - 5 * t} {yy + 10} L{ax + 7 * t} {yy + 16} L{ax - 5 * t} {yy + 22} Z" fill="#34d399"/>')
        parts.append(f'<text x="672" y="{yy + 48}" fill="#cbd5e1" font-size="10" text-anchor="middle">{lab}</text>')
    parts.append('<text x="672" y="436" fill="#94a3b8" font-size="9.5" text-anchor="middle">Green = direction of tooth movement</text>')
    parts.append(_lines(410, 474, ["Arch wires: gold, stainless steel 18/8, Nitinol (no bends, solder or weld), beta titanium T.M.A. (weldable), Elgiloy, Optiflex 1992.",
                                   "Ideal wire: high spring back, low stiffness, high formability, high resilience, least friction."], size=10, step=18, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch26_bends():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             '<text x="410" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">EDGEWISE BENDS &amp; STAGES OF TREATMENT (OAS p339-346)</text>',
             _panel(24, 48, 248, 230, "FIRST ORDER (in-out)"), _panel(286, 48, 248, 230, "SECOND ORDER (tipback)"), _panel(548, 48, 248, 230, "THIRD ORDER (torque)")]
    for tx, ty, r1, r2, lab in ((224, 118, 24, 17, "1"), (176, 134, 18, 14, "2"), (130, 134, 22, 18, "3"), (76, 160, 26, 22, "6")):
        parts.append(f'<ellipse cx="{tx}" cy="{ty + 14}" rx="{r1 - 4}" ry="{r2}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><text x="{tx}" y="{ty + 18}" fill="#cbd5e1" font-size="10" text-anchor="middle">{lab}</text>')
    parts.append('<path d="M250 104 L200 104 L196 122 L156 122 L152 104 L108 112 L102 122 L44 134" fill="none" stroke="#f59e0b" stroke-width="2.6"/>')
    parts.append('<text x="176" y="96" fill="#fbbf24" font-size="9.5" text-anchor="middle">Lateral inset</text><text x="112" y="100" fill="#fbbf24" font-size="9.5" text-anchor="middle">Canine offset</text><text x="60" y="118" fill="#fbbf24" font-size="9.5" text-anchor="middle">Molar offset</text>')
    parts.append(_lines(148, 228, ["Compensates for bucco-lingual", "prominence of the teeth"], size=10.5, step=18, anchor="middle"))
    for k, (tx, ang) in enumerate(((330, 0), (390, 0), (446, -14), (498, -14))):
        parts.append(f'<g transform="rotate({ang} {tx} 150)"><rect x="{tx - 21}" y="104" width="42" height="76" rx="12" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><rect x="{tx - 9}" y="136" width="18" height="14" fill="#94a3b8"/></g>')
    parts.append('<path d="M298 143 L412 143 L418 152 L462 141 L468 152 L522 139" fill="none" stroke="#f59e0b" stroke-width="2.6"/>')
    parts.append('<text x="472" y="94" fill="#fbbf24" font-size="9.5" text-anchor="middle">Posterior segment</text>')
    parts.append(_lines(410, 228, ["Corrects mesio-distal", "axial inclination"], size=10.5, step=18, anchor="middle"))
    parts.append(_side_incisor(660, 146, -20))
    parts.append('<rect x="688" y="166" width="16" height="22" fill="#94a3b8" transform="rotate(-20 696 177)"/><rect x="706" y="166" width="16" height="11" fill="#f59e0b" transform="rotate(20 714 172)"/><path d="M736 184 Q748 164 728 152" fill="none" stroke="#34d399" stroke-width="2.6"/><path d="M732 146 L720 150 L730 160 Z" fill="#34d399"/><text x="756" y="140" fill="#6ee7b7" font-size="9.5" text-anchor="middle">Twist</text>')
    parts.append(_lines(672, 228, ["Twisted wire moves the root", "bucco-lingually"], size=10.5, step=18, anchor="middle"))
    steps = [("1. Levelling &amp; alignment", ["Light round NiTi or", "braided steel wires", "Rotations corrected"]), ("2. Over bite reduction", ["Intrude anteriors or", "extrude posteriors", "Before overjet"]),
             ("3. Overjet &amp; space", ["Sliding: .018 x .025 or", ".019 x .025 steel", "Loops: T, omega, others"]), ("4. Final positioning", [".016 steel or", "rectangular beta titanium", "Settling elastics"])]
    for i, (t, rows) in enumerate(steps):
        x = 24 + i * 197
        parts.append(f'<rect x="{x}" y="296" width="181" height="122" rx="8" fill="#13223e" stroke="#8b5cf6" stroke-width="1.4"/><text x="{x + 90}" y="320" fill="#c4b5fd" font-size="11" font-weight="700" text-anchor="middle">{t}</text>')
        parts.append(_lines(x + 90, 346, rows, size=10.2, step=20, anchor="middle"))
        if i < 3:
            parts.append(f'<path d="M{x + 184} 352 L{x + 194} 358 L{x + 184} 364 Z" fill="#34d399"/>')
    parts.append(_lines(410, 446, ["E arch (late 1800's) - Pin and tube (1912) - Ribbon arch (1925) - Edgewise (1928, slot 0.022 x 0.028 inch): all by Angle",
                                   "Begg: light wire differential force, 3 stages  |  Straight wire: Andrews, 1970's  |  Lingual: Craven Kurz, 1976"], size=10.5, step=22, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _arrow(x1, y1, x2, y2, colour="#34d399", width=2.4):
    """Straight arrow with a triangular head at (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5 or 1
    ux, uy = dx / n, dy / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{colour}" stroke-width="{width}"/>'
            f'<path d="M{x2} {y2} L{bx - 5 * uy:.1f} {by + 5 * ux:.1f} L{bx + 5 * uy:.1f} {by - 5 * ux:.1f} Z" fill="{colour}"/>')


def _title(w, text):
    return f'<text x="{w / 2}" y="32" fill="#a78bfa" font-size="15" font-weight="700" text-anchor="middle">{text}</text>'


def _side_arches(x, y, lower_dx=0, gap=0):
    """Side view of both arches facing right: molar, molar, premolar, premolar, canine, incisor. y is the occlusal line."""
    out = []
    ws = [38, 38, 26, 26, 26, 22]
    cx = x
    for i, w in enumerate(ws):
        h = 34 if i != 4 else 40
        out.append(f'<path d="M{cx + 2} {y - h} Q{cx + w / 2} {y - h - 8} {cx + w - 2} {y - h} L{cx + w - 1} {y - 8} Q{cx + w / 2} {y + 2} {cx + 1} {y - 8} Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
        lx = cx + lower_dx
        ly = y + gap
        out.append(f'<path d="M{lx + 2} {ly + h} Q{lx + w / 2} {ly + h + 8} {lx + w - 2} {ly + h} L{lx + w - 1} {ly + 10} Q{lx + w / 2} {ly} {lx + 1} {ly + 10} Z" fill="#13223e" stroke="#94a3b8" stroke-width="1.4"/>')
        cx += w
    return "".join(out)


def _svg_ch27_general():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             _title(820, "MYOFUNCTIONAL APPLIANCES: CLASSIFICATION &amp; PRINCIPLES (OAS p347-351)"),
             '<rect x="290" y="48" width="240" height="32" rx="8" fill="#2e1065" stroke="#8b5cf6" stroke-width="1.6"/><text x="410" y="69" fill="#ddd6fe" font-size="12.5" font-weight="700" text-anchor="middle">Functional appliances</text>']
    cols = [("I. Site and force", ["Tooth borne active:", "screws or springs", "Tooth borne passive:", "activator, Herbst", "Tissue borne passive:", "Frankel"]),
            ("II. Muscle", ["Myotonic:", "muscle mass", "", "Myodynamic:", "muscle activity"]),
            ("III. Removal", ["Removable:", "activator, bionator", "", "Fixed:", "Herbst, Jasper", "Jumper"]),
            ("IV. Group", ["I: force direct to teeth", "(screen, inclined plane)", "II: repositions mandible", "(activator, bionator)", "III: works in vestibule", "(Frankel, screen)"])]
    for i, (t, rows) in enumerate(cols):
        x = 24 + i * 197
        parts.append(f'<path d="M410 80 L410 92 L{x + 90} 92 L{x + 90} 104" fill="none" stroke="#64748b" stroke-width="1.4"/>')
        parts.append(_panel(x, 104, 181, 150, t))
        parts.append(_lines(x + 90, 148, rows, step=17, anchor="middle"))
    parts.append(_panel(24, 270, 378, 96, "FORCE APPLICATION"))
    parts.append(_panel(418, 270, 378, 96, "FORCE ELIMINATION"))
    for x, a, b in ((24, "Change in form", "Adaptation in function"), (418, "Function rehabilitated", "Change in form")):
        parts.append(f'<rect x="{x + 16}" y="306" width="152" height="40" rx="6" fill="#13223e" stroke="#f59e0b"/><text x="{x + 92}" y="322" fill="#fbbf24" font-size="9.5" text-anchor="middle">PRIMARY</text><text x="{x + 92}" y="338" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{a}</text>')
        parts.append(_arrow(x + 172, 326, x + 206, 326))
        parts.append(f'<rect x="{x + 210}" y="306" width="152" height="40" rx="6" fill="#13223e" stroke="#34d399"/><text x="{x + 286}" y="322" fill="#6ee7b7" font-size="9.5" text-anchor="middle">SECONDARY</text><text x="{x + 286}" y="338" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{b}</text>')
    for i, (t, r) in enumerate((("Bite planes", "act on eruption"), ("Shields or screens", "act on tongue-lip-cheek balance"), ("Construction bite", "repositions the mandible"))):
        x = 24 + i * 262
        parts.append(f'<rect x="{x}" y="384" width="248" height="52" rx="8" fill="#13223e" stroke="#8b5cf6"/><text x="{x + 124}" y="405" fill="#c4b5fd" font-size="11.5" font-weight="700" text-anchor="middle">{t}</text><text x="{x + 124}" y="424" fill="#cbd5e1" font-size="10.5" text-anchor="middle">{r}</text>')
    parts.append(_lines(410, 462, ["Actions: orthopaedic, dento-alveolar, muscular", "Best age: 10 years to the pubertal growth phase. Test the profile first: visual treatment objective"], size=10.8, step=20, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch27_screen():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             _title(820, "VESTIBULAR SCREEN &amp; LIP BUMPER (OAS p353-356)"),
             _panel(24, 48, 378, 300, "VESTIBULAR SCREEN: sagittal section"), _panel(418, 48, 378, 300, "LIP BUMPER: lower arch")]
    parts.append('<path d="M120 90 L176 90 Q188 120 184 146 L150 150 L120 140 Z" fill="#334155" stroke="#64748b"/><path d="M120 330 L172 330 Q186 296 182 262 L148 256 L120 266 Z" fill="#334155" stroke="#64748b"/>')
    parts.append('<path d="M158 140 L182 140 Q196 172 190 204 Q180 208 176 198 Q160 172 158 140 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M156 264 L178 264 Q184 234 176 208 Q168 204 166 212 Q154 236 156 264 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
    parts.append('<path d="M202 104 Q220 150 216 206 Q220 260 200 312" fill="none" stroke="#f59e0b" stroke-width="8" stroke-linecap="round"/>')
    parts.append('<path d="M236 92 Q262 120 256 160 Q276 180 250 202 Q274 224 254 250 Q262 290 236 326" fill="none" stroke="#fda4af" stroke-width="2"/>')
    parts.append(_lines(290, 124, ["Acrylic shield,", "to the sulcus depth"], colour="#fbbf24"))
    parts.append('<line x1="286" y1="126" x2="216" y2="140" stroke="#fbbf24" stroke-width="1"/>')
    parts.append(_lines(290, 184, ["Lips: keep sealed"], colour="#fda4af"))
    parts.append('<line x1="286" y1="180" x2="266" y2="182" stroke="#fda4af" stroke-width="1"/>')
    parts.append(_lines(290, 240, ["Gap = 2-3 mm", "wax relief"], colour="#7dd3fc"))
    parts.append('<line x1="286" y1="242" x2="196" y2="248" stroke="#7dd3fc" stroke-width="1"/>')
    parts.append(_lines(290, 300, ["Wear: night +", "2-3 hours by day"]))
    parts.append(_lines(36, 200, ["Tongue", "force"], colour="#6ee7b7") + _arrow(82, 200, 146, 200))
    # lower arch, incisors at the bottom
    arch = [(607, 296, 9), (587, 292, 9), (567, 283, 11), (550, 263, 12), (538, 238, 12), (528, 206, 16), (520, 170, 16)]
    for x, y, r in arch:
        for xx in (x, 1214 - x) if x != 607 else (597, 617):
            parts.append(f'<circle cx="{xx}" cy="{y}" r="{r}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/>')
    parts.append('<rect x="502" y="196" width="10" height="22" rx="2" fill="#94a3b8"/><rect x="702" y="196" width="10" height="22" rx="2" fill="#94a3b8"/>')
    parts.append('<path d="M507 200 L507 240 Q514 316 607 324 Q700 316 707 240 L707 200" fill="none" stroke="#f59e0b" stroke-width="3"/>')
    parts.append('<path d="M552 312 Q580 323 607 324 Q634 323 662 312" fill="none" stroke="#fb7185" stroke-width="9" stroke-linecap="round" opacity="0.85"/>')
    parts.append(_lines(607, 100, ["0.9 mm wire in 0.93 mm round molar tubes", "Maxillary version: Denholtz appliance"], anchor="middle"))
    parts.append(_lines(430, 262, ["Wire clear", "of the teeth"], colour="#fbbf24") + _lines(728, 296, ["Acrylic", "3 to 3"], colour="#fda4af"))
    parts.append(_arrow(607, 240, 607, 280) + _lines(607, 214, ["Tongue tilts", "incisors forwards"], colour="#6ee7b7", step=15, anchor="middle"))
    parts.append(_lines(410, 374, ["Screen modifications: Hotz metal ring (lip exercises) | lingual screen (tongue thrust) | holes closed in phases (mouth breathers)",
                                   "Lip bumper: lip sucking, hyperactive mentalis, anchorage, limited molar distalization, space regaining",
                                   "Both can apply or eliminate muscle force"], size=10.8, step=22, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch27_activator():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "ACTIVATOR: TRIMMING &amp; CONSTRUCTION BITE (OAS p357-362)")]
    up = '<path d="M{a} 92 L{b} 92 Q{c} 130 {d} 160 Q{e} 164 {f} 152 Q{g} 122 {a} 92 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'

    def incisor(x):
        return up.format(a=x - 14, b=x + 12, c=x + 24, d=x + 18, e=x + 8, f=x + 4, g=x - 10)

    titles = ("INCISOR INTRUSION", "MOLAR INTRUSION", "PROTRUSION", "RETRUSION")
    for i, t in enumerate(titles):
        parts.append(_panel(24 + i * 197, 48, 181, 196, t))
    # 1 incisal edge loaded
    x = 120
    parts.append(incisor(x) + f'<path d="M50 150 Q90 176 {x - 2} 164 L{x + 26} 168 L{x + 24} 184 Q80 196 50 178 Z" fill="#fb7185" opacity="0.75"/><circle cx="{x + 25}" cy="144" r="5" fill="#f59e0b"/>' + _arrow(x + 40, 150, x + 40, 104))
    parts.append(_lines(114, 212, ["Incisal edge loaded;", "bow placed incisally"], anchor="middle", step=16))
    # 2 molar cusp tips
    parts.append('<path d="M266 92 L356 92 L352 132 Q340 160 326 148 Q311 134 296 148 Q282 160 270 132 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'
                 '<path d="M262 154 L272 154 Q284 160 296 154 L326 154 Q338 160 350 154 L360 154 L360 182 L262 182 Z" fill="#fb7185" opacity="0.75"/>'
                 '<text x="311" y="126" fill="#7dd3fc" font-size="10" text-anchor="middle">Fossa free</text>' + _arrow(370, 150, 370, 104))
    parts.append(_lines(311, 212, ["Only cusp tips loaded;", "fossae and fissures free"], anchor="middle", step=16))
    # 3 protrusion
    x = 510
    parts.append(incisor(x) + f'<path d="M446 78 Q470 96 {x - 15} 94 Q{x - 10} 124 {x + 3} 154 L{x - 6} 176 Q470 168 440 178 Z" fill="#fb7185" opacity="0.75"/><circle cx="{x + 42}" cy="128" r="5" fill="#f59e0b"/>' + _arrow(x + 24, 106, x + 66, 106))
    parts.append(_lines(508, 212, ["Lingual surface loaded;", "passive bow, off the tooth"], anchor="middle", step=16))
    # 4 retrusion
    x = 716
    parts.append(incisor(x) + f'<path d="M640 78 Q664 96 {x - 38} 98 Q{x - 32} 128 {x - 16} 160 L{x - 20} 178 Q664 170 634 178 Z" fill="#fb7185" opacity="0.75"/><circle cx="{x + 27}" cy="132" r="5" fill="#f59e0b"/>' + _arrow(x + 62, 120, x + 28, 120))
    parts.append(_lines(705, 212, ["Lingual acrylic trimmed;", "active bow on the tooth"], anchor="middle", step=16))
    # Class II molars
    parts.append(_panel(24, 260, 378, 168, "CLASS II BUCCAL SEGMENTS"))
    parts.append('<text x="60" y="300" fill="#94a3b8" font-size="10" text-anchor="middle">Distal</text><text x="366" y="300" fill="#94a3b8" font-size="10" text-anchor="middle">Mesial</text>')
    for cx in (150, 206, 262):
        parts.append(f'<rect x="{cx - 24}" y="306" width="48" height="36" rx="10" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><path d="M{cx + 6} 342 Q{cx + 22} 342 {cx + 24} 326" fill="none" stroke="#fb7185" stroke-width="5"/>')
        parts.append(f'<rect x="{cx - 24}" y="366" width="48" height="36" rx="10" fill="#13223e" stroke="#94a3b8" stroke-width="1.5"/><path d="M{cx - 6} 366 Q{cx - 22} 366 {cx - 24} 382" fill="none" stroke="#fb7185" stroke-width="5"/>')
    parts.append(_arrow(116, 324, 74, 324) + _arrow(296, 384, 338, 384))
    parts.append(_lines(294, 328, ["Upper: mesio-lingual"], colour="#fda4af", size=10) + _lines(34, 388, ["Lower:", "disto-lingual"], colour="#fda4af", size=10, step=14))
    parts.append('<text x="213" y="420" fill="#94a3b8" font-size="10" text-anchor="middle">Lingual surfaces, acrylic contact in red</text>')
    # bites
    parts.append(_panel(418, 260, 378, 168, "CONSTRUCTION BITE (mm)"))
    rows = [("", "Forward", "Opening"), ("Usual", "4-5", "2-3 beyond freeway"), ("Large advance", "7-8", "2-4"), ("H activator", "marked", "minimal"), ("V activator", "3-5", "4-6"), ("Class III", "2 backward", "5")]
    for i, (a, b, c) in enumerate(rows):
        y = 302 + i * 22
        col = "#c4b5fd" if i == 0 else "#e2e8f0"
        parts.append(f'<text x="434" y="{y}" fill="#fbbf24" font-size="11">{a}</text><text x="600" y="{y}" fill="{col}" font-size="11" text-anchor="middle">{b}</text><text x="720" y="{y}" fill="{col}" font-size="11" text-anchor="middle">{c}</text>')
    parts.append(_lines(410, 456, ["Orange dot = labial bow (0.8 or 0.9 mm wire). Red = acrylic. Green arrow = tooth movement",
                                   "H activator: horizontal growers. V activator: vertical growers. Final trimming is done at the chair side"], size=10.8, step=22, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch27_modifications():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             _title(820, "MODIFICATIONS OF THE ACTIVATOR (OAS p362-366)")]
    data = [("KARWETZKY TYPE I", "Class II, division 1", "Longer lower leg behind", 1), ("KARWETZKY TYPE II", "Class III", "Longer lower leg in front", -1), ("KARWETZKY TYPE III", "Asymmetric advancement", "One side each way", 0)]
    for i, (t, use, leg, d) in enumerate(data):
        x = 24 + i * 262
        parts.append(_panel(x, 48, 248, 212, t))
        parts.append(f'<text x="{x + 222}" y="90" fill="#94a3b8" font-size="9.5" text-anchor="middle">Front</text>')
        if d:
            parts.append(f'<rect x="{x + 34}" y="100" width="180" height="26" rx="8" fill="#fb7185" opacity="0.6"/><rect x="{x + 34}" y="150" width="180" height="26" rx="8" fill="#fb7185" opacity="0.85"/>')
            long_x, short_x = (x + 104, x + 144) if d == 1 else (x + 144, x + 104)
            parts.append(f'<path d="M{long_x} 168 L{long_x} 94 Q{x + 124} 74 {short_x} 94 L{short_x} 118" fill="none" stroke="#f59e0b" stroke-width="3"/>')
            parts.append(_arrow(x + 90, 194, x + 160, 194) if d == 1 else _arrow(x + 160, 194, x + 90, 194))
        else:
            parts.append(f'<path d="M{x + 60} 184 Q{x + 60} 92 {x + 124} 92 Q{x + 188} 92 {x + 188} 184 L{x + 162} 184 Q{x + 162} 118 {x + 124} 118 Q{x + 86} 118 {x + 86} 184 Z" fill="#fb7185" opacity="0.7"/>')
            parts.append(_arrow(x + 40, 178, x + 40, 118) + _arrow(x + 208, 118, x + 208, 178))
            parts.append(f'<text x="{x + 124}" y="160" fill="#cbd5e1" font-size="10" text-anchor="middle">Occlusal view</text>')
        parts.append(_lines(x + 124, 222, [use, leg], anchor="middle", step=18))
    items = [("Schwarz", ["Split halves, elastic bow", "Step wise advancement"]), ("Wunderer", ["Anterior screw", "Mostly Class III"]), ("Schmuth", ["Cybernator: reduced", "anterior acrylic"]),
             ("Propulsor", ["Muhlemann, Hotz", "No wire components"]), ("Palate free", ["Metzelder", "Longer wear, TMJ cases"]), ("Herren", ["3-4 mm past neutral", "+100 gm per mm"])]
    for i, (t, rows) in enumerate(items):
        x = 24 + (i % 3) * 262
        y = 276 + (i // 3) * 80
        parts.append(f'<rect x="{x}" y="{y}" width="248" height="68" rx="8" fill="#13223e" stroke="#8b5cf6" stroke-width="1.3"/><text x="{x + 124}" y="{y + 20}" fill="#c4b5fd" font-size="11.5" font-weight="700" text-anchor="middle">{t}</text>')
        parts.append(_lines(x + 124, y + 39, rows, anchor="middle", step=16))
    parts.append('<text x="410" y="452" fill="#cbd5e1" font-size="10.8" text-anchor="middle">Orange = U bow at the first permanent molar. Squeezing the bow moves the lower plate in the direction of the green arrow</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch27_frankel():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             _title(820, "FUNCTION REGULATOR 2 OF FRANKEL (OAS p366-370)"),
             _panel(24, 48, 440, 330, "FRONT VIEW"), _panel(480, 48, 316, 330, "LOWER ARCH: occlusal view")]
    cx = 244
    teeth, xs = _front_teeth(cx, 130)
    parts.append(teeth)
    for k in range(6):
        w = 22
        x = cx - 66 + k * w
        parts.append(f'<path d="M{x + 1} 214 L{x + w - 1} 214 L{x + w - 3} 258 Q{x + w / 2} 266 {x + 3} 258 Z" fill="#13223e" stroke="#94a3b8" stroke-width="1.3"/>')
    parts.append('<path d="M112 100 Q88 96 84 130 L80 300 Q84 326 116 320 L136 300 L134 220 L126 180 Z" fill="#fb7185" opacity="0.75"/><path d="M376 100 Q400 96 404 130 L408 300 Q404 326 372 320 L352 300 L354 220 L362 180 Z" fill="#fb7185" opacity="0.75"/>')
    parts.append('<path d="M108 140 L142 118 L172 118 L172 164 L316 164 L316 118 L346 118 L380 140" fill="none" stroke="#f59e0b" stroke-width="2.8"/>')
    parts.append('<path d="M112 176 L140 176 Q160 168 150 154 Q138 146 130 160" fill="none" stroke="#7dd3fc" stroke-width="2.4"/><path d="M376 176 L348 176 Q328 168 338 154 Q350 146 358 160" fill="none" stroke="#7dd3fc" stroke-width="2.4"/>')
    parts.append('<path d="M112 204 L376 204" fill="none" stroke="#a78bfa" stroke-width="2.4"/>')
    parts.append('<ellipse cx="200" cy="306" rx="32" ry="14" fill="#fb7185" opacity="0.85"/><ellipse cx="288" cy="306" rx="32" ry="14" fill="#fb7185" opacity="0.85"/>')
    parts.append('<path d="M110 288 L172 304 M316 304 L378 288 M212 304 L230 304 L244 286 L258 304 L276 304" fill="none" stroke="#34d399" stroke-width="2.6"/>')
    parts.append(_lines(244, 92, ["Labial bow (passive)"], colour="#fbbf24", anchor="middle") + _lines(32, 200, ["Canine", "loop"], colour="#7dd3fc", step=14)
                 + '<line x1="66" y1="196" x2="112" y2="178" stroke="#7dd3fc" stroke-width="1"/>' + _lines(456, 200, ["Buccal", "shield"], colour="#fda4af", step=14, anchor="end")
                 + _lines(244, 342, ["Lip pads (Pellots) with 0.9 mm support wires,", "7 mm below the gingival margin; inverted V at the frenum"], anchor="middle"))
    # lower occlusal view, front at the bottom
    arch = [(616, 300, 8), (599, 293, 8), (583, 280, 10), (572, 256, 12), (564, 228, 13), (556, 192, 17), (550, 152, 17)]
    parts.append('<path d="M594 140 L594 228 Q600 264 638 266 Q676 264 682 228 L682 140 L666 140 L664 222 Q660 244 638 246 Q616 244 612 222 L610 140 Z" fill="#fb7185" opacity="0.75"/>')
    for x, y, r in arch:
        for xx in ((x + 12, 1276 - x - 12) if x == 616 else (x, 1276 - x)):
            parts.append(f'<circle cx="{xx}" cy="{y}" r="{r}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
    parts.append('<path d="M520 136 L526 250 Q528 262 538 258 L532 136 Z" fill="#fb7185" opacity="0.75"/><path d="M756 136 L750 250 Q748 262 738 258 L744 136 Z" fill="#fb7185" opacity="0.75"/>')
    parts.append('<path d="M530 243 L600 240 M746 243 L676 240" stroke="#a78bfa" stroke-width="3" fill="none"/>')
    parts.append('<path d="M618 262 Q612 276 624 288 M658 262 Q664 276 652 288" stroke="#34d399" stroke-width="2.4" fill="none"/>')
    parts.append(_lines(638, 92, ["Lingual pad (red U): trains forward posture", "Lingual crossover wire (violet): 1.25 mm"], anchor="middle"))
    parts.append(_lines(638, 336, ["Lower lingual springs (green): stop supra-eruption,", "screen tongue pressure, procline incisors"], anchor="middle"))
    parts.append(_lines(410, 404, ["FR 1: Class I (1a), Class II division 1 (1b up to 5 mm, 1c over 7 mm overjet)  |  FR 2: Class II, divisions 1 and 2",
                                   "FR 3: Class III, lip pads in the upper vestibule  |  FR 4: open bite, bimaxillary protrusion  |  FR 5: with head gear",
                                   "Construction bite: not more than 2.5 to 3 mm forward. Shields and pads pull on the periosteum and hold the muscles away"], size=10.8, step=24, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch27_bionator_twin():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             _title(820, "BIONATOR &amp; TWIN BLOCK (OAS p373-376)"),
             _panel(24, 48, 340, 300, "STANDARD BIONATOR: from above"), _panel(380, 48, 416, 300, "TWIN BLOCK: side view")]
    parts.append('<path d="M96 300 Q86 120 194 104 Q302 120 292 300 L236 300 L236 210 Q232 150 194 146 Q156 150 152 210 L152 300 Z" fill="#fb7185" opacity="0.7"/>')
    parts.append('<path d="M150 200 L168 214 L172 268 Q194 300 216 268 L220 214 L238 200" fill="none" stroke="#f59e0b" stroke-width="3.4"/>')
    parts.append('<path d="M110 196 L82 196 L74 268 L66 266 L78 180 Q96 90 194 88 Q292 90 310 180 L322 266 L314 268 L306 196 L278 196" fill="none" stroke="#7dd3fc" stroke-width="2.6"/>')
    parts.append(_lines(194, 322, ["Palatal arch 1.2 mm (orange), 1 mm off the mucosa", "Vestibular wire 0.9 mm (blue)"], anchor="middle"))
    parts.append(_lines(194, 246, ["Distal"], colour="#fbbf24", anchor="middle", size=9.5))
    # twin block: distal left, mesial right
    parts.append(_side_arches(500, 176, 0, 54))
    parts.append('<path d="M498 176 L604 176 L576 204 L576 228 L498 228 Z" fill="#fb7185" opacity="0.8"/>')
    parts.append('<path d="M610 176 L664 196 L664 230 L580 230 L580 206 Z" fill="#f59e0b" opacity="0.8"/>')
    parts.append(_arrow(600, 292, 668, 292) + _lines(634, 312, ["Mandible guided forwards"], colour="#6ee7b7", anchor="middle"))
    parts.append(_lines(392, 194, ["Upper block:", "lingual cusps, to", "mesial of upper 5"], colour="#fda4af", step=15) + _lines(692, 206, ["Lower block:", "to distal", "of lower 5"], colour="#fbbf24", step=15))
    parts.append(_lines(588, 92, ["Blocks interlock at 45 degrees; lower molars free to erupt", "Bite: 5-7 mm forward, 3-5 mm open (premolar region)"], anchor="middle"))
    parts.append(_lines(410, 376, ["Class III bionator: palatal arch reversed, wire over lower incisors  |  Open bite bionator: anterior maxillary acrylic stops tongue thrust",
                                   "Twin block retention: modified arrow head clasps (upper), interdental ball clasps (lower)",
                                   "Concorde face bow: 200 grams each side for 8-10 hours a day; intermaxillary force 150 gms"], size=10.8, step=22, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch27_fixed_functional():
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>',
             _title(820, "HERBST APPLIANCE &amp; JASPER JUMPER (OAS p376-380)"),
             _panel(24, 48, 378, 262, "HERBST: rigid telescopic"), _panel(418, 48, 378, 262, "JASPER JUMPER: flexible module")]
    for x0 in (112, 506):
        parts.append(_side_arches(x0, 176, 0, 4))
        parts.append(f'<text x="{x0 - 30}" y="184" fill="#94a3b8" font-size="10" text-anchor="middle">Back</text><text x="{x0 + 206}" y="184" fill="#94a3b8" font-size="10" text-anchor="middle">Front</text>')
    parts.append('<line x1="158" y1="154" x2="198" y2="183" stroke="#94a3b8" stroke-width="11" stroke-linecap="round"/><line x1="196" y1="181" x2="224" y2="201" stroke="#f59e0b" stroke-width="5"/><circle cx="158" cy="154" r="5" fill="#fbbf24"/><circle cx="224" cy="201" r="5" fill="#fbbf24"/>')
    parts.append(_lines(116, 104, ["Tube: upper first molar"]) + '<line x1="164" y1="108" x2="159" y2="147" stroke="#64748b"/>' + _lines(252, 262, ["Plunger: lower first premolar"], anchor="middle") + '<line x1="236" y1="250" x2="226" y2="208" stroke="#64748b"/>')
    parts.append('<line x1="506" y1="150" x2="682" y2="150" stroke="#cbd5e1" stroke-width="1.6"/><line x1="506" y1="202" x2="682" y2="202" stroke="#cbd5e1" stroke-width="1.6"/>')
    parts.append('<path d="M553 150 Q574 230 632 202" fill="none" stroke="#fb7185" stroke-width="8" stroke-linecap="round" opacity="0.9"/><circle cx="553" cy="150" r="5" fill="#fbbf24"/><circle cx="634" cy="202" r="5" fill="#fbbf24"/>')
    parts.append(_lines(500, 104, ["Ball pin in face bow tube of upper 6"]) + '<line x1="560" y1="108" x2="554" y2="143" stroke="#64748b"/>' + _lines(640, 262, ["Lexan bead on the wire, distal to lower canine"], anchor="middle", size=10) + '<line x1="640" y1="250" x2="635" y2="210" stroke="#64748b"/>')
    parts.append(_arrow(110, 290, 64, 290) + _lines(118, 294, ["Upper: distal"], size=10) + _arrow(320, 290, 366, 290) + _lines(312, 294, ["Lower: mesial"], size=10, anchor="end"))
    parts.append(_arrow(504, 290, 458, 290) + _lines(512, 294, ["Upper: distal"], size=10) + _arrow(714, 290, 760, 290) + _lines(706, 294, ["Lower: mesial"], size=10, anchor="end"))
    parts.append(_lines(213, 336, ["Emil Herbst, Berlin 1905; Pancherz, 1979", "Banded or bonded; 6-8 months", "SNB increases, SNA decreases", "Risk: breakage, dual bite, posterior open bite"], anchor="middle", step=20))
    parts.append(_lines(607, 336, ["J.J. Jasper, 1980; seven sizes, 26-38 mm", "Module = measured distance + 12 mm", "Skeletal to dento-alveolar effect 40:60", "Greater mandibular freedom than Herbst"], anchor="middle", step=20))
    parts.append('<text x="410" y="432" fill="#94a3b8" font-size="10.5" text-anchor="middle">Both hold the mandible forwards all day: fixed, tooth borne functional appliances for Class II</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch28_facebow():
    parts = [_SVG_OPEN.format(w=820, h=460), '<rect width="820" height="460" fill="#0b1329" rx="12"/>',
             _title(820, "FACE BOW &amp; LINE OF FORCE ON THE MOLAR (OAS p383-386)"),
             _panel(24, 48, 320, 300, "FACE BOW: from above"), _panel(360, 48, 436, 300, "CENTRE OF RESISTANCE OF THE MOLAR")]
    arch = [(174, 148, 9), (157, 154, 10), (143, 167, 11), (132, 186, 12), (125, 210, 12), (119, 238, 16)]
    for x, y, r in arch:
        for xx in (x, 368 - x):
            parts.append(f'<circle cx="{xx}" cy="{y}" r="{r}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
    parts.append('<path d="M99 250 L99 220 Q100 112 184 110 Q268 112 269 220 L269 250" fill="none" stroke="#7dd3fc" stroke-width="2.8"/>')
    parts.append('<rect x="94" y="230" width="10" height="18" rx="2" fill="#94a3b8"/><rect x="264" y="230" width="10" height="18" rx="2" fill="#94a3b8"/><circle cx="99" cy="224" r="4" fill="#34d399"/><circle cx="269" cy="224" r="4" fill="#34d399"/>')
    parts.append('<path d="M66 262 Q54 262 56 250 Q56 128 184 102 Q312 128 312 250 Q314 262 302 262" fill="none" stroke="#f59e0b" stroke-width="3.6"/><rect x="170" y="99" width="28" height="13" rx="4" fill="#fb7185"/>')
    parts.append('<text x="184" y="90" fill="#fda4af" font-size="10.5" text-anchor="middle">Junction (midline)</text>')
    parts.append(_lines(184, 284, ["Outer bow 1.5 mm (orange), hook at its end", "Inner bow 1.25 mm (blue), in the molar tubes", "Green = stops, mesial to the tubes"], anchor="middle", step=19))
    for i, (t, y, e, rot, dx) in enumerate((("THROUGH", 134, "Bodily movement", 0, 0), ("BELOW", 164, "Distal crown tipping", 14, 0), ("ABOVE", 104, "Distal root tipping", -14, 0))):
        x = 382 + i * 138
        parts.append(f'<g transform="rotate({rot} {x + 62} 134)" opacity="0.55"><path d="M{x + 42} 172 L{x + 46} 108 Q{x + 50} 94 {x + 56} 108 L{x + 62} 146 L{x + 68} 108 Q{x + 74} 94 {x + 78} 108 L{x + 82} 172 Q{x + 62} 194 {x + 42} 172 Z" fill="none" stroke="#34d399" stroke-width="1.6" stroke-dasharray="4,3" transform="translate({-12 if rot == 0 else 0},0)"/></g>')
        parts.append(f'<path d="M{x + 42} 172 L{x + 46} 108 Q{x + 50} 94 {x + 56} 108 L{x + 62} 146 L{x + 68} 108 Q{x + 74} 94 {x + 78} 108 L{x + 82} 172 Q{x + 62} 194 {x + 42} 172 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
        parts.append(f'<circle cx="{x + 62}" cy="134" r="5" fill="#fb7185"/>' + _arrow(x + 118, y, x + 6, y, colour="#f59e0b"))
        parts.append(f'<text x="{x + 62}" y="226" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">{t}</text><text x="{x + 62}" y="246" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{e}</text>')
    parts.append(_lines(578, 278, ["Red dot = centre of resistance, mid-root. Distal is to the left", "Maxilla: posterosuperior aspect of the zygomaticomaxillary suture", "Dental arch: between the premolar roots"], anchor="middle", step=20))
    parts.append(_lines(410, 378, ["Orthodontic force: 50-100 grams, moves teeth  |  Orthopaedic force: over 400 grams, changes skeletal tissue",
                                   "Wear 12-14 hours a day: minimum tooth movement, maximum skeletal change",
                                   "Change the line of force by the length of the outer bow or its angle to the inner bow"], size=10.8, step=24, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _head_profile(x, y):
    """Head in side view facing right; about 170 wide and 200 tall from (x, y)."""
    return (f'<path d="M{x + 44} {y + 200} L{x + 40} {y + 160} Q{x + 2} {y + 128} {x + 4} {y + 78} Q{x + 8} {y + 6} {x + 84} {y + 2} Q{x + 146} {y + 4} {x + 150} {y + 62} '
            f'L{x + 164} {y + 96} L{x + 152} {y + 102} L{x + 156} {y + 114} L{x + 150} {y + 122} L{x + 154} {y + 132} Q{x + 156} {y + 154} {x + 138} {y + 156} L{x + 104} {y + 158} L{x + 100} {y + 200}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'
            f'<ellipse cx="{x + 66}" cy="{y + 96}" rx="7" ry="12" fill="none" stroke="#94a3b8" stroke-width="1.4"/><circle cx="{x + 134}" cy="{y + 66}" r="3" fill="#94a3b8"/>')


def _svg_ch28_headgear():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "HEAD GEARS: TYPES &amp; ROTATION (OAS p386-389)")]
    for i, (t, rows) in enumerate((("CERVICAL", ["Down and distal", "Extrudes upper molars", "Low mandibular angle"]), ("OCCIPITAL", ["Up and distal"]), ("COMBINATION", ["Equal pulls: distal and", "slightly upward"]))):
        x = 24 + i * 174
        parts.append(_panel(x, 48, 164, 290, t))
        parts.append(f'<g transform="translate({x + 8},78) scale(0.86)">' + _head_profile(0, 0) + '</g>')
        hx, hy = x + 96, 186
        parts.append(f'<path d="M{x + 138} 180 L{hx} {hy}" stroke="#f59e0b" stroke-width="3" fill="none"/>')
        if i != 1:
            parts.append(_arrow(hx, hy, x + 46, 206))
        if i != 0:
            parts.append(f'<path d="M{x + 13} 134 L{x + 56} 128 L{x + 72} 80" fill="none" stroke="#fb7185" stroke-width="6"/>' + _arrow(hx, hy, x + 58, 134))
        parts.append(_lines(x + 82, 284, rows, anchor="middle", step=18, size=10.2))
    parts.append(_panel(552, 48, 244, 290, "FORCE AND ROTATION"))
    for k, (oy, lab, y1, y2, dent) in enumerate(((78, "A", 118, 124, "Dentition: clockwise"), (208, "B", 62, 84, "Dentition: anticlockwise"))):
        parts.append(f'<path d="M596 {oy + 14} Q650 {oy} 706 {oy + 22} L716 {oy + 84} L586 {oy + 84} Z" fill="#13223e" stroke="#64748b" stroke-width="1.4"/><rect x="586" y="{oy + 84}" width="130" height="16" rx="5" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
        parts.append(f'<circle cx="612" cy="{oy + 34}" r="5" fill="#fb7185"/><circle cx="672" cy="{oy + 74}" r="5" fill="#7dd3fc"/>')
        ya, yb = (oy + 108, oy + 112) if k == 0 else (oy + 52, oy + 62)
        parts.append(_arrow(726, ya, 562, yb, colour="#f59e0b"))
        parts.append(f'<text x="564" y="{oy + 22}" fill="#c4b5fd" font-size="13" font-weight="700">{lab}</text>')
        parts.append(_lines(730, oy + 34, ["Maxilla:", "clock-", "wise"], size=9.5, step=13, colour="#fda4af"))
        parts.append(_lines(730, oy + 78, ["Teeth:", "clockwise" if k == 0 else "anti-", "" if k == 0 else "clockwise"], size=9.5, step=13, colour="#7dd3fc"))
    parts.append(_lines(410, 362, ["A: force below both centres of resistance. B: force below that of the maxilla (red) but above that of the dentition (blue). Front is to the right"], size=10.5, anchor="middle"))
    for i, (t, a, b) in enumerate((("Orthopaedic", "350-450 gms / side", "12-14 hrs / day"), ("Anchorage", "300 gms / side", "about 10 hrs / day"), ("Distalization", "force not stated", "at least 14 hrs / day"), ("Space maintenance", "force not stated", "about 8 hrs / day"))):
        x = 24 + i * 197
        parts.append(f'<rect x="{x}" y="380" width="181" height="76" rx="8" fill="#13223e" stroke="#8b5cf6" stroke-width="1.3"/><text x="{x + 90}" y="402" fill="#c4b5fd" font-size="11.5" font-weight="700" text-anchor="middle">{t}</text>')
        parts.append(_lines(x + 90, 422, [a, b], anchor="middle", step=19))
    parts.append(_lines(410, 482, ["Unilateral distalization: more force on the side of the longer outer bow", "Line of force through the centre of resistance: no rotation"], size=10.8, step=20, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch28_facemask():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             _title(820, "FACE MASK: REVERSE PULL HEAD GEAR (OAS p389-393)")]
    for i, t in enumerate(("DELAIRE", "TUBINGER", "PETIT")):
        x = 24 + i * 172
        c = x + 80
        parts.append(_panel(x, 48, 160, 268, t))
        parts.append(f'<path d="M{c - 50} 140 Q{c - 52} 84 {c} 82 Q{c + 52} 84 {c + 50} 140 Q{c + 48} 212 {c} 236 Q{c - 48} 212 {c - 50} 140 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><circle cx="{c - 20}" cy="142" r="3" fill="#94a3b8"/><circle cx="{c + 20}" cy="142" r="3" fill="#94a3b8"/><path d="M{c} 150 L{c - 6} 174 L{c + 6} 174" fill="none" stroke="#94a3b8" stroke-width="1.3"/><path d="M{c - 15} 192 Q{c} 199 {c + 15} 192" fill="none" stroke="#fda4af" stroke-width="2"/>')
        parts.append(f'<rect x="{c - 24}" y="100" width="48" height="18" rx="6" fill="#fb7185"/><path d="M{c - 28} 220 Q{c} 204 {c + 28} 220 Q{c} 248 {c - 28} 220 Z" fill="#fb7185"/>')
    c = 104
    parts.append(f'<path d="M{c - 24} 108 L{c - 60} 108 L{c - 60} 196 L{c - 28} 220 M{c + 24} 108 L{c + 60} 108 L{c + 60} 196 L{c + 28} 220 M{c - 60} 196 L{c + 60} 196" fill="none" stroke="#f59e0b" stroke-width="3"/>')
    c = 276
    parts.append(f'<path d="M{c - 8} 118 L{c - 8} 144 L{c - 20} 160 L{c - 20} 216 M{c + 8} 118 L{c + 8} 144 L{c + 20} 160 L{c + 20} 216 M{c - 36} 196 L{c + 36} 196" fill="none" stroke="#f59e0b" stroke-width="3"/>')
    c = 448
    parts.append(f'<path d="M{c} 118 L{c} 212 M{c - 34} 196 L{c + 34} 196" fill="none" stroke="#f59e0b" stroke-width="3"/>')
    for c, rows in ((104, ["Squarish wire frame,", "away from the face"]), (276, ["Two midline rods;", "sliding cap and bar"]), (448, ["Single midline rod;", "cap, cup, bar adjust"])):
        parts.append(_lines(c, 270, rows, anchor="middle", step=18))
    parts.append(_panel(544, 48, 252, 268, "DIRECTION OF PULL"))
    parts.append(_side_arches(560, 178, 0, 4))
    parts.append('<line x1="556" y1="180" x2="786" y2="180" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5,4"/>')
    parts.append(_arrow(660, 164, 782, 203, colour="#34d399"))
    parts.append('<text x="766" y="172" fill="#94a3b8" font-size="9.5" text-anchor="middle">Occlusal</text>')
    parts.append(_lines(670, 104, ["15-20 degrees downward:", "pure forward translation"], colour="#6ee7b7", anchor="middle"))
    parts.append(_lines(670, 256, ["Parallel pull: forward translation", "with upward rotation of the maxilla"], anchor="middle"))
    parts.append(_lines(410, 344, ["Hickham type: chin and top of the head, 15% head and 85% chin; long arms end behind the ears; unilateral force possible",
                                   "Force: about 450 gms (1 pound) per side, 12-14 hours a day  |  250 gm/side: 13 months  |  1600-3000 gms: 4-21 days",
                                   "Anchorage: chin alone may alter mandibular growth; forehead alone is uncomfortable in sleep; both spread the load",
                                   "Use: growing patient with a retrusive maxilla and prognathic mandible"], size=10.8, step=25, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch28_chincup():
    parts = [_SVG_OPEN.format(w=820, h=430), '<rect width="820" height="430" fill="#0b1329" rx="12"/>',
             _title(820, "CHIN CUP: OCCIPITAL &amp; VERTICAL PULL (OAS p393-394)"),
             _panel(24, 48, 378, 276, "OCCIPITAL PULL"), _panel(418, 48, 378, 276, "VERTICAL PULL")]
    for x in (54, 448):
        parts.append(_head_profile(x, 88))
        parts.append(f'<path d="M{x + 118} 246 Q{x + 122} 226 {x + 156} 218 Q{x + 164} 244 {x + 140} 250 Z" fill="#fb7185"/>')
    parts.append('<path d="M60 150 L132 146 L142 92" fill="none" stroke="#fb7185" stroke-width="7"/>' + _arrow(182, 232, 134, 156))
    parts.append('<path d="M534 90 L548 160" fill="none" stroke="#fb7185" stroke-width="7"/><path d="M454 170 L548 160" fill="none" stroke="#fb7185" stroke-width="5" opacity="0.6"/>' + _arrow(576, 230, 549, 116))
    parts.append(_lines(236, 116, ["Most commonly used", "Class III: mild to moderate", "mandibular prognathism", "", "Best if incisors can come", "close to edge to edge", "", "Lower incisors tip lingually"], step=18))
    parts.append(_lines(630, 116, ["Anchorage: parietal region", "", "Steep mandibular", "plane angle", "", "Excessive anterior facial", "height, open bite"], step=18))
    parts.append(_lines(410, 354, ["Force at delivery: 150-300 grams per side. Raised over two months to 450-700 grams per side. Wear: 12-14 hours a day",
                                   "Purpose: restrict forward and downward growth of the mandible",
                                   "Custom made from a chin impression in self cure acrylic, or pre-fabricated"], size=10.8, step=24, anchor="middle"))
    parts.append('</svg>')
    return "".join(parts)


def _card(x, y, w, h, title, rows, size=10.2, step=16, stroke="#8b5cf6", colour="#c4b5fd"):
    """Titled box with centred text rows."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#13223e" stroke="{stroke}" stroke-width="1.3"/>'
            f'<text x="{x + w / 2}" y="{y + 20}" fill="{colour}" font-size="11.5" font-weight="700" text-anchor="middle">{title}</text>'
            + _lines(x + w / 2, y + 39, rows, size=size, step=step, anchor="middle"))


def _incisor_pair(x, y, up=(0, 0), up_plan=None, low=(0, 0), low_plan=None, s=0.8):
    """Upper and lower incisor in side view facing right. Each position is (angle, dx); a plan is drawn dashed green."""
    out = [f'<g transform="translate({x},{y}) scale({s})">']
    for sign, now, plan, dx0 in ((1, up, up_plan, 8), (-1, low, low_plan, -8)):
        g = f'<g transform="translate({dx0},{-52 if sign == 1 else 52}) scale(1,{sign})">'
        out.append(g + _side_incisor(now[1], 0, now[0]))
        if plan:
            out.append(_side_incisor(plan[1], 0, plan[0], dash=True, colour="#34d399", py=plan[2] if len(plan) > 2 else 0))
        out.append('</g>')
    out.append('</g>')
    return "".join(out)


def _svg_ch29_incisors():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "PLANNING THE FINAL INTERINCISAL RELATION (OAS p396-398)")]
    cells = [("A. Class I", dict(up=(-12, 0), low=(-12, 0)), ["Maintain the relation"]),
             ("B. Class II div 1", dict(up=(-32, 18), up_plan=(-10, 2), low=(-12, 0)), ["Class I base:", "retrocline upper"]),
             ("C. Class II div 1, mild", dict(up=(-28, 26), up_plan=(-12, 0), low=(-12, 0)), ["Retrocline and move", "bodily, fixed appliance"]),
             ("D. Class II div 1, severe", dict(up=(-20, 14), low=(-12, -20), low_plan=(-12, 6)), ["Growth modification", "or surgery"]),
             ("E. Class II div 2, mild", dict(up=(14, 2), up_plan=(-10, 0, 40), low=(-8, 0)), ["Palatal root torque", "of upper incisors"]),
             ("F. Class II div 2, severe", dict(up=(14, -4), up_plan=(-18, 12), low=(-8, -18), low_plan=(-8, 6)), ["Procline upper, then growth", "modification or surgery"]),
             ("G. Pseudo Class III", dict(up=(-6, -10), up_plan=(-26, 10), low=(-12, 6)), ["Procline upper incisors"]),
             ("H. Class III, severe", dict(up=(-8, -8), up_plan=(-26, 12), low=(-20, 14), low_plan=(-2, 0)), ["Procline upper,", "retrocline lower"])]
    for i, (t, kw, rows) in enumerate(cells):
        x, y = 24 + (i % 4) * 196, 48 + (i // 4) * 218
        parts.append(_panel(x, y, 184, 206, t))
        parts.append(_incisor_pair(x + 92, y + 98, s=0.62, **kw))
        parts.append(_lines(x + 92, y + 180, rows, anchor="middle", step=15, size=10.2))
    parts.append(_lines(410, 498, ["White = present position. Dashed green = planned position. Labial side is to the right"], anchor="middle", size=10.8))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch29_extraction():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "SPACE, EXTRACTION AND ANCHORAGE PLANNING (OAS p398-402)")]
    names = ["6", "5", "4", "3", "2", "1"]
    ws = [26, 18, 18, 18, 16, 18]
    cases = [("Class I", 1, 1, "Class I", 0), ("Class II", 1, 0, "Class II", -13), ("Class II", 1, 1, "Class I", -10), ("Class III", 0, 1, "Class III", 13), ("Class III", 1, 1, "Class I", 10)]
    for i, (c, up, lo, mol, dx) in enumerate(cases):
        x = 24 + i * 156
        parts.append(_panel(x, 48, 148, 212, c))
        for row, ext, y, off in ((0, up, 92, 0), (1, lo, 128, dx)):
            cx = x + 17 + off
            for n, w in zip(names, ws):
                gone = ext and n == "4"
                col = "#fb7185" if gone else "#e2e8f0"
                parts.append(f'<rect x="{cx + 1}" y="{y}" width="{w - 2}" height="28" rx="5" fill="{"none" if gone else "#0f1b38"}" stroke="{col}" stroke-width="1.3"{" stroke-dasharray=" + chr(34) + "3,3" + chr(34) if gone else ""}/><text x="{cx + w / 2}" y="{y + 18}" fill="{col}" font-size="10" text-anchor="middle">{"x" if gone else n}</text>')
                cx += w
        parts.append(_lines(x + 74, 182, ["Extract: " + ("both arches" if up and lo else "upper only" if up else "lower only"), "Final molar: " + mol, "Final canine: Class I"], anchor="middle", step=20, size=10.8))
        parts.append(f'<text x="{x + 74}" y="248" fill="#6ee7b7" font-size="10" text-anchor="middle">{["Keeps buccal occlusion", "Most Class II cases", "Lower crowding", "Spares the maxilla", "Alternative"][i]}</text>')
    parts.append(_card(24, 276, 378, 122, "SPACE LEDGER", ["Crowding: 1 mm for every mm", "Proclination: 2 mm for every 1 mm of reduction", "Rotated anteriors and levelling the curve of Spee need space", "Molar correction", "Anchorage loss: almost 40% of extraction space"]))
    parts.append(_card(418, 276, 378, 122, "ANCHORAGE DEMAND RISES WITH", ["More teeth being moved", "Multi-rooted posterior teeth", "Bodily movement (tipping is less demanding)", "Long treatment duration", "Grades: maximum, moderate, minimum"]))
    parts.append(_card(24, 412, 378, 88, "APPLIANCE", ["Growing skeletal case: growth modulating appliance", "Simple tipping: removable", "Bodily, root, rotation, axial movement: fixed"]))
    parts.append(_card(418, 412, 378, 88, "RELAPSE FACTORS", ["Stretched periodontal ligament (gingival fibres)", "Unstable occlusion", "Continuation of the growth pattern"]))
    parts.append('</svg>')
    return "".join(parts)


def _front_crown(x, y, w, h, rot=0, colour="#e2e8f0"):
    """Upper anterior crown from the front, hanging down from (x, y)."""
    return (f'<path d="M{x + 3} {y + 4} Q{x + w / 2} {y - 8} {x + w - 3} {y + 4} L{x + w} {y + h - 4} Q{x + w / 2} {y + h + 3} {x} {y + h - 4} Z" fill="#13223e" stroke="{colour}" stroke-width="1.5" transform="rotate({rot} {x + w / 2} {y})"/>')


def _svg_ch30_diastema():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "MIDLINE DIASTEMA: UGLY DUCKLING STAGE &amp; CLOSURE (OAS p403-407)"),
             _panel(24, 48, 378, 222, "UGLY DUCKLING STAGE")]
    for sx in (1, -1):
        g = f'<g transform="translate(213,0) scale({sx},1)">'
        g += '<g transform="rotate(-9 32 160)"><path d="M18 164 L24 104 Q30 92 36 104 L46 164 L48 214 Q32 220 16 214 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/></g>'
        g += '<g transform="rotate(-16 76 160)"><path d="M62 166 L68 110 Q73 98 78 110 L88 166 L89 208 Q76 213 62 208 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/></g>'
        g += '<g transform="rotate(12 112 100)"><path d="M100 104 Q112 140 124 104 L118 78 L106 78 Z" fill="#2e1065" stroke="#fbbf24" stroke-width="1.5"/></g>'
        g += _arrow(98, 122, 74, 122, colour="#fb7185") + '</g>'
        parts.append(g)
    parts.append(_lines(213, 246, ["Canines (yellow) push the lateral roots mesially; central crowns diverge", "Closes by itself when the canines erupt"], anchor="middle", size=10.4, step=15))
    parts.append(_card(418, 48, 378, 222, "THREE PHASES", ["1. REMOVAL OF CAUSE", "Habit breaker, frenectomy, extraction of mesiodens", "", "2. ACTIVE TREATMENT", "Removable: finger springs, split labial bow", "Fixed: elastics, chain, closed coil spring, M spring", "", "3. RETENTION, long term", "Lingual bonded retainer; banded or Hawley's retainer", "Blanch test and notched bone: thick frenum"], step=18, size=10.6))
    for i, t in enumerate(("FINGER SPRINGS", "SPLIT LABIAL BOW", "ELASTIC OR COIL SPRING", "M SPRING")):
        x = 24 + i * 196
        c = x + 92
        parts.append(_panel(x, 284, 184, 220, t))
        for k, (dx, w, h) in enumerate(((9, 32, 52), (43, 25, 44), (70, 21, 46))):
            for xx in (c + dx, c - dx - w):
                parts.append(_front_crown(xx, 366, w, h))
        if i == 0:
            for sgn in (1, -1):
                parts.append(f'<circle cx="{c + sgn * 52}" cy="336" r="6" fill="none" stroke="#f59e0b" stroke-width="2"/><path d="M{c + sgn * 58} 338 L{c + sgn * 42} 404 M{c + sgn * 46} 334 L{c + sgn * 30} 324" fill="none" stroke="#f59e0b" stroke-width="2"/>')
                parts.append(_arrow(c + sgn * 36, 392, c + sgn * 14, 392))
        elif i == 1:
            parts.append(f'<path d="M{c + 78} 340 L{c + 66} 340 L{c + 66} 384 L{c - 41} 384 L{c - 41} 396" fill="none" stroke="#f59e0b" stroke-width="2"/><path d="M{c - 78} 336 L{c - 66} 336 L{c - 66} 392 L{c + 41} 392 L{c + 41} 402" fill="none" stroke="#7dd3fc" stroke-width="2"/>')
        else:
            parts.append(f'<line x1="{c - 90}" y1="390" x2="{c + 90}" y2="390" stroke="#94a3b8" stroke-width="1.6"/>')
            for dx in (25, 55, 80, -25, -55, -80):
                parts.append(f'<rect x="{c + dx - 5}" y="385" width="10" height="10" rx="2" fill="#94a3b8"/>')
            if i == 2:
                z = " ".join(f"L{c - 18 + j * 4} {386 if j % 2 else 394}" for j in range(1, 10))
                parts.append(f'<path d="M{c - 20} 390 {z} L{c + 20} 390" fill="none" stroke="#34d399" stroke-width="2.2"/>')
            else:
                parts.append(f'<path d="M{c - 25} 388 L{c - 14} 344 L{c} 368 L{c + 14} 344 L{c + 25} 388" fill="none" stroke="#f59e0b" stroke-width="2.2"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="4.5" fill="#0b1329" stroke="#f59e0b" stroke-width="2"/>' for a, b in ((c - 14, 342), (c, 370), (c + 14, 342))))
        parts.append(_lines(c, 446, [["Placed distal to", "the central incisors"], ["0.7 mm hard steel wire;", "each half reaches the distal of", "the opposite central incisor"], ["Stretched between the", "central incisors"], ["Three helices; activate by", "closing the helices"]][i], anchor="middle", size=10.2, step=17))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch30_rotations():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             _title(820, "SPACING, CROWDING AND DEROTATION (OAS p409-414)")]
    tooth = '<ellipse cx="{x}" cy="{y}" rx="17" ry="25" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6" transform="rotate({r} {x} {y})"/>'
    for i, t in enumerate(("A. ROTATION WEDGE", "B. RESILIENT WIRE", "C. ELASTIC THREAD", "D. COUPLE")):
        x = 24 + i * 196
        c = x + 92
        parts.append(_panel(x, 48, 184, 210, t))
        parts.append(tooth.format(x=c - 50, y=140, r=0) + tooth.format(x=c + 50, y=140, r=0) + tooth.format(x=c, y=142, r=32))
        parts.append(f'<line x1="{c - 84}" y1="104" x2="{c + 84}" y2="104" stroke="#94a3b8" stroke-width="2.2"/>' if i != 1 else f'<path d="M{c - 84} 104 L{c - 44} 104 Q{c - 16} 106 {c + 6} 116 Q{c + 20} 120 {c + 34} 106 L{c + 84} 104" fill="none" stroke="#34d399" stroke-width="2.4"/>')
        for bx, by, r in ((c - 50, 110, 0), (c + 50, 110, 0), (c + 12, 119, 32)):
            parts.append(f'<rect x="{bx - 7}" y="{by - 4}" width="14" height="8" rx="2" fill="#94a3b8" transform="rotate({r} {bx} {by})"/>')
        if i == 0:
            parts.append(f'<path d="M{c + 16} 106 L{c + 30} 106 L{c + 24} 124 Z" fill="#f59e0b"/>')
        if i in (2, 3):
            parts.append(f'<circle cx="{c - 13}" cy="165" r="4" fill="#fb7185"/>')
        if i == 2:
            parts.append(f'<path d="M{c - 13} 165 Q{c - 36} 146 {c - 22} 104" fill="none" stroke="#fb7185" stroke-width="2.4"/>')
        if i == 3:
            parts.append(f'<path d="M{c - 13} 165 L{c - 50} 168" stroke="#fb7185" stroke-width="2.4" fill="none"/><path d="M{c + 12} 117 L{c + 50} 109" stroke="#fb7185" stroke-width="2.4" fill="none"/>')
        parts.append(f'<path d="M{c + 21} 162 A28 28 0 0 1 {c + 2} 176" fill="none" stroke="#34d399" stroke-width="2"/><path d="M{c - 5} 176 L{c + 4} 171 L{c + 5} 181 Z" fill="#34d399"/>' if i < 0 else "")
        parts.append(_lines(c, 206, [["Wedged between the arch", "wire and the tooth"], ["Nickel titanium wire", "engaged in the slot;", "mild rotations"], ["From the lingual attachment", "around the tooth to the", "arch wire buccally"], ["Threads pull both", "buccally and lingually"]][i], anchor="middle", size=10.2, step=16))
    parts.append(_card(24, 272, 252, 128, "SPACING", ["Arch length exceeds tooth material", "Remove the cause", "Labial bow; elastic chain or thread", "Peg lateral: regain space, then crown", "Missing lateral: consolidate, prosthesis"]))
    parts.append(_card(284, 272, 252, 128, "CROWDING", ["Tooth material exceeds arch length", "1 mm of space for every 1 mm", "Gain space first", "Multilooped archwires or", "nickel-titanium wires"]))
    parts.append(_card(544, 272, 252, 128, "ROTATIONS", ["Anterior: occupy less, need space", "Posterior: occupy more, give space", "Mild: Z spring with a labial bow", "Multiple: fixed appliance", "Vertical slot: derotation spring"]))
    parts.append(_card(24, 414, 772, 66, "RETENTION OF ROTATIONS", ["Supra-alveolar and transeptal gingival fibres readapt very slowly: long term retention, with pericision", "(circumferential supracrestal fibrotomy) as an adjunct"], stroke="#f59e0b", colour="#fbbf24", size=10.6))
    parts.append('</svg>')
    return "".join(parts)


def _jaw_profile(x, y, mx=0, md=0, s=1.0):
    """Lower face in side view facing right with maxilla and mandible blocks; mx and md shift each jaw forward (+) or back (-)."""
    c1 = "#f59e0b" if mx else "#94a3b8"
    c2 = "#f59e0b" if md else "#94a3b8"
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M96 0 L112 30 Q114 36 104 38 Q{106 + mx} 44 {112 + mx} 52 Q{108 + mx} 58 {104 + mx} 60 Q{104 + md} 64 {108 + md} 70 Q{102 + md} 78 {106 + md} 92 Q{104 + md} 106 {88 + md} 106 L40 100" fill="none" stroke="#e2e8f0" stroke-width="1.7"/>'
            f'<path d="M30 30 L{92 + mx} 30 L{98 + mx} 44 L{94 + mx} 56 L34 54 Z" fill="#13223e" stroke="{c1}" stroke-width="1.7"/>'
            f'<path d="M16 34 L28 36 L34 62 L{92 + md} 62 L{98 + md} 76 L{94 + md} 98 L38 94 Q22 90 16 34 Z" fill="#13223e" stroke="{c2}" stroke-width="1.7"/></g>')


def _flow_box(x, y, w, h, text, fill="#13223e", stroke="#8b5cf6", colour="#e2e8f0", size=10.2):
    """Rounded box with centred lines; text is a list."""
    y0 = y + h / 2 - (len(text) - 1) * 6.5 + 3.5
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>' + _lines(x + w / 2, y0, text, colour=colour, size=size, step=13, anchor="middle")


def _elbow(x1, y1, x2, y2, colour="#64748b"):
    m = (y1 + y2) / 2
    return f'<path d="M{x1} {y1} L{x1} {m} L{x2} {m} L{x2} {y2}" fill="none" stroke="{colour}" stroke-width="1.4"/>'


def _svg_ch31_flow():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "CLASS II MALOCCLUSION: TREATMENT FLOWCHART (OAS p417-423)")]
    for (a, b, c, d) in ((410, 80, 210, 100), (410, 80, 610, 100), (210, 130, 140, 150), (210, 130, 356, 150), (610, 130, 464, 150), (610, 130, 684, 150),
                         (140, 178, 62, 206), (140, 178, 160, 206), (140, 178, 258, 206), (684, 178, 562, 206), (684, 178, 710, 206),
                         (62, 252, 62, 276), (160, 252, 160, 276), (258, 252, 258, 276), (356, 178, 410, 276), (464, 178, 410, 276), (562, 252, 562, 276), (710, 252, 660, 276), (710, 252, 758, 276)):
        parts.append(_elbow(a, b, c, d))
    hot = dict(fill="#2e1065", colour="#ddd6fe")
    ans = dict(stroke="#34d399", colour="#6ee7b7")
    parts += [_flow_box(320, 50, 180, 30, ["Class II malocclusion"], size=12, **hot),
              _flow_box(140, 100, 140, 30, ["Growing patient"], size=11.5, **hot), _flow_box(540, 100, 140, 30, ["Non growing patient"], size=11.5, **hot),
              _flow_box(90, 150, 100, 28, ["Skeletal Class II"]), _flow_box(308, 150, 96, 28, ["Dental Class II"]), _flow_box(416, 150, 96, 28, ["Dental Class II"]), _flow_box(634, 150, 100, 28, ["Skeletal Class II"]),
              _flow_box(16, 206, 92, 46, ["Maxillary", "prognathism"]), _flow_box(114, 206, 92, 46, ["Both"]), _flow_box(212, 206, 92, 46, ["Mandibular", "retrognathism"]),
              _flow_box(510, 206, 104, 46, ["Mild to", "moderate"]), _flow_box(658, 206, 104, 46, ["Severe"]),
              _flow_box(16, 276, 92, 60, ["Headgear to", "restrict", "maxillary", "growth"], **ans), _flow_box(114, 276, 92, 60, ["Headgear and", "myofunctional", "therapy"], **ans), _flow_box(212, 276, 92, 60, ["Myofunctional", "therapy"], **ans),
              _flow_box(356, 276, 108, 60, ["Orthodontic", "treatment", "as needed"], **ans), _flow_box(510, 276, 100, 60, ["Orthodontic", "camouflage by", "extraction"], **ans),
              _flow_box(616, 276, 92, 60, ["Prognathic", "maxilla:", "surgical", "setback"], **ans), _flow_box(714, 276, 94, 60, ["Retrognathic", "mandible:", "surgical", "advancement"], **ans)]
    for i, (t, mx, md) in enumerate((("Maxillary protrusion", 14, 0), ("Mandibular retrusion", 0, -16), ("Both", 14, -16))):
        x = 24 + i * 172
        parts.append(f'<rect x="{x}" y="352" width="162" height="150" rx="8" fill="#101a33" stroke="#8b5cf6" stroke-width="1.3"/>' + _jaw_profile(x + 14, 362, mx, md) + f'<text x="{x + 81}" y="490" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">{t}</text>')
    parts.append(_card(544, 352, 252, 150, "CAMOUFLAGE NEEDS", ["Too old for growth modification", "Mild to moderate skeletal Class II", "Reasonably well aligned teeth", "Good vertical proportions", "", "First premolars usually extracted"], step=17))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch31_div2():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             _title(820, "CLASS II: DIVISION 1 VERSUS DIVISION 2 (OAS p415-424)"),
             _panel(24, 48, 250, 250, "DIVISION 1"), _panel(286, 48, 250, 250, "DIVISION 2"), _panel(548, 48, 248, 250, "DIVISION 2: front view")]
    parts.append(_incisor_pair(130, 152, up=(-34, 26), low=(-10, -14), s=0.72))
    parts.append('<path d="M212 88 Q236 98 226 126 Q218 138 208 132" fill="none" stroke="#fda4af" stroke-width="2.4"/><path d="M146 172 Q142 154 158 158 Q176 168 172 198 Q176 220 166 240" fill="none" stroke="#fda4af" stroke-width="2.4"/>')
    parts.append(_lines(200, 214, ["Lip trap"], colour="#fda4af"))
    parts.append(_lines(149, 262, ["Proclined upper incisor, increased overjet", "Convex profile, short upper lip"], anchor="middle", step=17))
    parts.append(_incisor_pair(406, 146, up=(18, -4), low=(0, -2), s=0.72).replace("translate(8,-52)", "translate(12,-30)"))
    parts.append(_lines(411, 262, ["Retroclined upper incisor, deep bite", "Straight profile, deep mentolabial sulcus"], anchor="middle", step=17))
    parts.append('<g transform="translate(672,0)">' + "".join(_front_crown(a, 110, 30, 66) for a in (-31, 1)) + _front_crown(-58, 108, 34, 56, rot=-9, colour="#fbbf24") + _front_crown(24, 108, 34, 56, rot=9, colour="#fbbf24") + _front_crown(-92, 110, 28, 62) + _front_crown(64, 110, 28, 62) + '</g>')
    parts.append(_lines(672, 206, ["Laterals (yellow) overlap the", "retroclined centrals", "", "Severe: trauma to the upper palatal", "and lower labial gingiva"], anchor="middle", step=17))
    parts.append(_card(24, 312, 378, 136, "DIVISION 1: muscles and arch", ["Abnormal buccinator activity: narrow upper arch", "Posterior crossbite tendency", "Hyperactive mentalis", "Lip seal often lacking", "Treat: growth modification, camouflage or surgery"], step=18))
    parts.append(_card(418, 312, 378, 136, "DIVISION 2: treatment", ["Anterior bite plane, anchor bends or reverse curve of Spee", "Torquing springs: roots lingually, crowns buccally", "Mixed dentition: procline incisors to resemble division 1,", "then a functional appliance", "Broad square face, backward path of closure"], step=18))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch32_flow():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "CLASS III MALOCCLUSION: TREATMENT FLOWCHART (OAS p427-432)")]
    for (a, b, c, d) in ((410, 80, 210, 100), (410, 80, 610, 100), (210, 130, 140, 150), (210, 130, 356, 150), (610, 130, 464, 150), (610, 130, 684, 150),
                         (140, 178, 62, 206), (140, 178, 160, 206), (140, 178, 258, 206), (684, 178, 562, 206), (684, 178, 710, 206),
                         (62, 252, 62, 276), (160, 252, 160, 276), (258, 252, 258, 276), (356, 178, 410, 276), (464, 178, 410, 276), (562, 252, 562, 276), (710, 252, 660, 276), (710, 252, 758, 276)):
        parts.append(_elbow(a, b, c, d))
    hot = dict(fill="#2e1065", colour="#ddd6fe")
    ans = dict(stroke="#34d399", colour="#6ee7b7")
    parts += [_flow_box(320, 50, 180, 30, ["Class III malocclusion"], size=12, **hot),
              _flow_box(140, 100, 140, 30, ["Growing patient"], size=11.5, **hot), _flow_box(540, 100, 140, 30, ["Non-growing patient"], size=11.5, **hot),
              _flow_box(90, 150, 100, 28, ["Skeletal Class III"]), _flow_box(308, 150, 96, 28, ["Dental Class III"]), _flow_box(416, 150, 96, 28, ["Dental Class III"]), _flow_box(634, 150, 100, 28, ["Skeletal Class III"]),
              _flow_box(16, 206, 92, 46, ["Maxillary", "retrognathism"]), _flow_box(114, 206, 92, 46, ["Both"]), _flow_box(212, 206, 92, 46, ["Mandibular", "prognathism"]),
              _flow_box(510, 206, 104, 46, ["Mild to", "moderate"]), _flow_box(658, 206, 104, 46, ["Severe"]),
              _flow_box(16, 276, 92, 60, ["Face mask", "to protract", "maxilla"], **ans), _flow_box(114, 276, 92, 60, ["Face mask, then", "chin cap or", "myofunctional"], **ans), _flow_box(212, 276, 92, 60, ["Chin cup", "therapy"], **ans),
              _flow_box(356, 276, 108, 60, ["Orthodontic", "treatment", "as needed"], **ans), _flow_box(510, 276, 100, 60, ["Orthodontic", "camouflage by", "extraction"], **ans),
              _flow_box(616, 276, 92, 60, ["Deficient", "maxilla:", "surgical", "advancement"], **ans), _flow_box(714, 276, 94, 60, ["Prognathic", "mandible:", "surgical", "set back"], **ans)]
    for i, (t, mx, md) in enumerate((("Maxillary deficiency", -14, 0), ("Mandibular excess", 0, 16), ("Both", -12, 14))):
        x = 24 + i * 172
        parts.append(f'<rect x="{x}" y="352" width="162" height="150" rx="8" fill="#101a33" stroke="#8b5cf6" stroke-width="1.3"/>' + _jaw_profile(x + 14, 362, mx, md) + f'<text x="{x + 81}" y="490" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">{t}</text>')
    parts.append(_card(544, 352, 252, 150, "WHY TREAT EARLY", ["Skeletal pattern can be intercepted", "Anterior crossbite locks the maxilla", "Upper incisors push the lower forward,", "so the mandible keeps growing", "", "Pseudo Class III: remove the cause"], step=17))
    parts.append('</svg>')
    return "".join(parts)


def _skull_blocks(x, y, max_rot=0, man_rot=0, excess=0):
    """Schematic cranium, maxilla and mandible facing right; rotations in degrees, positive = clockwise."""
    hot = "#f59e0b"
    c1 = hot if (max_rot or excess) else "#94a3b8"
    c2 = hot if man_rot else "#94a3b8"
    return (f'<g transform="translate({x},{y})">'
            '<path d="M4 66 Q0 8 62 4 Q122 6 126 56 L66 58 Z" fill="#13223e" stroke="#64748b" stroke-width="1.5"/>'
            f'<g transform="rotate({max_rot} 68 74)"><rect x="66" y="62" width="60" height="{22 + excess}" fill="#101a33" stroke="{c1}" stroke-width="1.8"/><rect x="68" y="{86 + excess}" width="60" height="10" rx="2" fill="#e2e8f0" opacity="0.85"/></g>'
            f'<g transform="translate(0,{excess})"><g transform="rotate({man_rot} 22 78)"><path d="M10 78 L28 70 L52 118 L126 118 L126 138 L42 138 Z" fill="#101a33" stroke="{c2}" stroke-width="1.8"/><rect x="66" y="104" width="60" height="10" rx="2" fill="#e2e8f0" opacity="0.85"/></g></g></g>')


def _svg_ch33_openbite():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "OPEN BITE: SKELETAL MECHANISMS &amp; TREATMENT (OAS p433-440)")]
    for i, (t, a, b, e, rows) in enumerate((("A", -8, 0, 0, ["Counter-clockwise", "maxillary rotation"]), ("B", 0, 7, 0, ["Clockwise", "mandibular rotation"]), ("C", -7, 6, 0, ["Combination of", "A and B"]), ("D", 0, 0, 14, ["Vertical maxillary", "excess"]))):
        x = 24 + i * 196
        parts.append(_panel(x, 48, 184, 226, t))
        parts.append(_skull_blocks(x + 22, 78, a, b, e))
        if a:
            parts.append(_arrow(x + 166, 152, x + 164, 124, colour="#fb7185"))
        if b:
            parts.append(_arrow(x + 168, 200, x + 164, 230, colour="#fb7185"))
        if e:
            parts.append(_arrow(x + 164, 156, x + 164, 136, colour="#fb7185") + _arrow(x + 164, 156, x + 164, 178, colour="#fb7185"))
        parts.append(_lines(x + 92, 250, rows, anchor="middle", step=15, size=10.6))
    parts.append(_panel(24, 288, 184, 216, "BOX ELASTICS"))
    for dx, w in ((-41, 20), (-20, 20), (1, 20), (22, 20)):
        parts.append(_front_crown(116 + dx, 326, w, 40))
        parts.append(f'<path d="M{118 + dx} 440 L{116 + dx} 408 Q{116 + dx + w / 2} 402 {116 + dx + w} 408 L{114 + dx + w} 440 Q{116 + dx + w / 2} 450 {118 + dx} 440 Z" fill="#13223e" stroke="#94a3b8" stroke-width="1.5"/>')
    parts.append('<rect x="85" y="346" width="63" height="78" rx="6" fill="none" stroke="#34d399" stroke-width="2.6"/>')
    parts.append(_lines(116, 470, ["Extrude the anteriors;", "mild to moderate cases"], anchor="middle", step=16))
    parts.append(_card(220, 288, 184, 216, "SKELETAL SIGNS", ["Lower anterior height up", "Upper anterior height down", "Posterior height down", "Steep mandibular plane", "Small body and ramus", "Long narrow face", "Divergent planes", "Steep cranial base"], step=20))
    parts.append(_card(416, 288, 184, 216, "TREAT ANTERIOR", ["Habit: crib", "", "Growing: FR IV or modified", "activator with bite blocks;", "vertical pull head gear", "with chin cup", "", "Adult skeletal: surgery"], step=20))
    parts.append(_card(612, 288, 184, 216, "POSTERIOR OPEN BITE", ["Ankylosed, submerged tooth", "Supernumerary, retained root", "Tongue, cheek or finger", "Failure of eruption", "", "Lateral tongue spikes", "Forced extrusion", "Crown on ankylosed teeth"], step=20))
    parts.append('</svg>')
    return "".join(parts)


def _molar_front(x, y, upper=True, colour="#e2e8f0"):
    """Posterior crown in frontal section, centred on x with cusps at y."""
    s = 1 if upper else -1
    return (f'<path d="M{x - 15} {y - 30 * s} L{x - 17} {y - 10 * s} L{x - 9} {y} L{x} {y - 9 * s} L{x + 9} {y} L{x + 17} {y - 10 * s} L{x + 15} {y - 30 * s}" fill="#13223e" stroke="{colour}" stroke-width="1.7"/>'
            f'<path d="M{x - 17} {y - 24 * s} Q{x} {y - 30 * s} {x + 17} {y - 24 * s}" fill="none" stroke="{colour}" stroke-width="1"/>')


def _svg_ch34_types():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>',
             _title(820, "CROSSBITE: TRANSVERSE RELATIONS (OAS p441-443)")]
    hot = "#f59e0b"
    for i, (t, l, r, rows) in enumerate((("A. NORMAL", 9, -9, ["Lower buccal cusps in", "the upper central fossae"]), ("B. UNILATERAL", 9, 9, ["One side: lower buccal", "cusps buccal to the upper"]), ("C. BILATERAL", -9, 9, ["Both sides", "in crossbite"]),
                                         ("D. BUCCAL NON-OCCL.", 34, -34, ["Scissors bite: uppers", "entirely buccal"]), ("E. LINGUAL NON-OCCL.", -34, 34, ["Uppers entirely lingual", "to the lowers"]))):
        x = 16 + i * 159
        c = x + 76
        parts.append(_panel(x, 48, 152, 218, t))
        ux = lx = (40, 40, 40, 50, 26)[i]
        parts.append(f'<path d="M{c - ux + 15} 122 Q{c} 74 {c + ux - 15} 122" fill="none" stroke="#e2e8f0" stroke-width="1.6"/>')
        parts.append(_molar_front(c - ux, 152) + _molar_front(c + ux, 152))
        yl = 150 if i > 2 else 146
        parts.append(_molar_front(c - lx + l * (0.9 if i > 2 else 1), yl, False, hot if i in (2, 3, 4) else "#94a3b8") + _molar_front(c + lx + r * (0.9 if i > 2 else 1), yl, False, hot if i in (1, 2, 3, 4) else "#94a3b8"))
        parts.append(_lines(c, 222, rows, anchor="middle", step=16, size=10.2))
    parts.append(_card(24, 282, 252, 176, "SKELETAL", ["Jaw size discrepancy", "Inherited or embryological", "", "Anterior: retarded or backward", "maxilla, or excess mandible", "Posterior: narrow upper arch"], step=20))
    parts.append(_card(284, 282, 252, 176, "DENTAL", ["Localized to one or more teeth", "", "Lingual eruption path", "Trauma displacing tooth buds", "Delayed deciduous eruption", "Supernumerary teeth, crowding"], step=20))
    parts.append(_card(544, 282, 252, 176, "FUNCTIONAL", ["Occlusal interference deviates", "the mandible on closure", "", "Unilateral posterior crossbite", "Pseudo Class III: anterior crossbite", "Acquired muscular reflex"], step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch34_appliances():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "MANAGEMENT OF CROSSBITE (OAS p446-448)"),
             _panel(24, 48, 184, 240, "TONGUE BLADE"), _panel(220, 48, 184, 240, "INCLINED PLANE"), _panel(416, 48, 184, 240, "CROSSBITE ELASTIC"), _panel(612, 48, 184, 240, "SPLIT PLATE")]
    parts.append(_incisor_pair(100, 150, up=(8, -14), low=(-8, 18), s=0.62))
    parts.append('<path d="M84 142 L90 135 L192 196 L186 205 Z" fill="#a16207" stroke="#fbbf24" stroke-width="1.2"/>' + _arrow(186, 190, 180, 160))
    parts.append(_lines(116, 246, ["Lower tooth is the fulcrum", "1-2 hours, about 2 weeks"], anchor="middle", step=17))
    parts.append(_incisor_pair(306, 144, up=(6, -18), low=(-6, 16), s=0.55).replace("translate(-8,52)", "translate(-8,82)"))
    parts.append('<path d="M286 152 L330 196 L330 210 Q312 206 300 214 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.8"/>' + _arrow(300, 146, 330, 174))
    parts.append(_lines(312, 246, ["Catlan's appliance: 45 degrees", "Not more than 6 weeks"], anchor="middle", step=17))
    parts.append(_molar_front(490, 148) + _molar_front(512, 156, False))
    parts.append('<path d="M474 122 Q500 152 530 182" fill="none" stroke="#34d399" stroke-width="2.6"/><circle cx="474" cy="122" r="4" fill="#fb7185"/><circle cx="530" cy="182" r="4" fill="#fb7185"/>')
    parts.append(_lines(508, 206, ["Buccal is to the right"], colour="#94a3b8", size=9.6, anchor="middle"))
    parts.append(_lines(508, 238, ["Upper palatal to lower buccal", "Day and night; maximum", "six weeks (extrudes teeth)"], anchor="middle", step=16))
    parts.append('<path d="M650 206 Q642 104 704 92 Q766 104 758 206 Q738 214 726 198 Q704 176 682 198 Q670 214 650 206 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6" data-tint=""/><path d="M724 97 L716 184" stroke="#0b1329" stroke-width="5" data-paper=""/><path d="M702 142 L740 146" stroke="#f59e0b" stroke-width="7"/>')
    parts.append(_lines(682, 164, ["Large:"], size=9.6, anchor="middle") + _lines(682, 176, ["anchorage"], size=9.6, anchor="middle") + _lines(742, 170, ["Small"], size=9.6, anchor="middle", colour="#fbbf24") + _arrow(752, 130, 780, 130))
    parts.append(_lines(704, 238, ["Jack screw joins the segments;", "small segment lies next to", "the crossbite"], anchor="middle", step=16))
    parts.append(_card(24, 302, 252, 200, "ANTERIOR CROSSBITE", ["Developing single tooth: tongue blade", "Palatal incisor with space: Catlan's", "One or two teeth: Z spring", "Deep bite: add a posterior bite plane", "Fixed: multilooped archwires", "", "Growing skeletal: face mask (maxilla)", "or chin cap (mandible)"], step=19))
    parts.append(_card(284, 302, 252, 200, "POSTERIOR CROSSBITE", ["Single molar: crossbite elastics", "Coffin spring: omega wire 1.25 mm", "Quad helix: four helices", "Both mainly dento-alveolar", "", "Bilateral skeletal:", "rapid maxillary expansion", "Unilateral: split plate or fixed"], step=19))
    parts.append(_card(544, 302, 252, 200, "INCLINED PLANE: DRAWBACKS", ["1. Speech problems", "2. Dietary restrictions", "3. Over 6 weeks: anterior open bite", "from supra-eruption of posteriors", "4. Frequent recementation"], step=22, stroke="#f59e0b", colour="#fbbf24"))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch35_deepbite():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "DEEP BITE: TYPES AND CORRECTION (OAS p451-456)")]
    for i, (t, dx, dy, rows) in enumerate((("NORMAL", -4, 10, ["Some overlap is normal"]), ("INCOMPLETE", -22, -4, ["Lower incisor touches neither", "tooth nor palate"]), ("COMPLETE", -17, -10, ["Contact with the upper incisor", "or palate: mucosal trauma"]))):
        x = 24 + i * 130
        c = x + 66
        parts.append(_panel(x, 48, 122, 232, t))
        parts.append(f'<path d="M{x + 6} 128 Q{c - 26} 124 {c - 2} 142" fill="none" stroke="#fda4af" stroke-width="1.8"/>')
        parts.append(f'<g transform="translate({c + 8},126) scale(0.62)">' + _side_incisor(0, 0, -22) + f'</g><g transform="translate({c + dx},{188 + dy}) scale(0.62,-0.62)">' + _side_incisor(0, 0, -16, colour="#94a3b8") + '</g>')
        parts.append(_lines(x + 61, 262, rows, anchor="middle", size=8.4, step=12))
    parts.append(_panel(418, 48, 184, 232, "ANTERIOR BITE PLANE"))
    parts.append('<path d="M430 116 Q500 100 542 138 L560 162 L560 172 L528 172 Q516 140 430 128 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.6"/>')
    parts.append('<g transform="translate(570,138) scale(0.6)">' + _side_incisor(0, 0, -12) + '</g><g transform="translate(544,209) scale(0.6,-0.6)">' + _side_incisor(0, 0, -6, colour="#94a3b8") + '</g>')
    parts.append(_molar_front(456, 172) + _molar_front(456, 184, False, "#94a3b8") + '<path d="M478 168 L478 186" stroke="#fbbf24" stroke-width="1.6"/><path d="M474 168 L482 168 M474 186 L482 186" stroke="#fbbf24" stroke-width="1.6"/><text x="502" y="194" fill="#fbbf24" font-size="9.6" text-anchor="middle">1.5-2 mm</text>')
    parts.append(_lines(510, 256, ["Posteriors disoccluded, free to erupt"], anchor="middle", size=9.6))
    parts.append(_panel(612, 48, 184, 232, "ANCHORAGE BEND"))
    for k in range(5):
        w = (30, 24, 22, 20, 18)[k]
        xx = (630, 662, 688, 712, 734)[k]
        parts.append(f'<rect x="{xx}" y="{122 - (6 if k > 2 else 0)}" width="{w}" height="34" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/><rect x="{xx + w / 2 - 5}" y="{134 - (6 if k > 2 else 0)}" width="10" height="9" fill="#94a3b8"/>')
    parts.append('<path d="M632 138 L658 138 L770 192" fill="none" stroke="#f59e0b" stroke-width="2.4"/>' + _arrow(744, 160, 744, 186))
    parts.append(_lines(704, 222, ["Lower arch: wire lies gingival to", "the slots; when engaged it", "intrudes the incisors"], anchor="middle", size=9.8, step=15))
    parts.append(_card(24, 294, 252, 208, "WHICH TYPE?", ["SKELETAL: mandible up and forward", "Reduced anterior facial height", "Reduced freeway space, parallel planes", "", "DENTAL: anterior over-eruption", "Curve of Spee, normal clearance", "", "DENTAL: molar infra-occlusion", "Short molar crowns, large clearance"], step=18))
    parts.append(_card(284, 294, 252, 208, "INTRUDE OR EXTRUDE?", ["INTRUDE ANTERIORS IF", "Short upper lip or gummy smile", "Normal clearance (2-4 mm)", "", "EXTRUDE POSTERIORS IF", "Only 2-3 mm of incisor shows", "Increased clearance", "Horizontal grower: mandible rotates", "down and back, face height increases"], step=18))
    parts.append(_card(544, 294, 252, 208, "APPLIANCES", ["Removable: anterior bite plane", "Myofunctional: trimmed activator,", "bionator (infra-occluded molars)", "", "Fixed: anchorage bends", "Reverse curve of Spee", "Utility arch: bypasses buccal teeth,", "activated by a V bend"], step=18))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch36_classification():
    from math import cos, sin, radians
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "CLEFT LIP AND PALATE: CLASSIFICATIONS (OAS p459-461)"),
             _panel(24, 48, 300, 292, "KERNAHAN'S STRIPPED Y"), _panel(336, 48, 222, 292, "SCHUCHARDT AND PFEIFER"), _panel(570, 48, 226, 292, "LAHSHAL (1987)")]
    cx, cy, r1, r2 = 174, 104, 44, 88
    cols = {"lip": "#fda4af", "alv": "#fbbf24", "hp": "#7dd3fc", "sp": "#6ee7b7"}
    for n, a0, a1, k in (("1", 180, 150, "lip"), ("2", 150, 120, "alv"), ("3", 120, 90, "hp"), ("6", 90, 60, "hp"), ("5", 60, 30, "alv"), ("4", 30, 0, "lip")):
        p = [(cx + r * cos(radians(a)), cy + r * sin(radians(a))) for r, a in ((r1, a0), (r2, a0), (r2, a1), (r1, a1))]
        parts.append(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} L{p[1][0]:.1f} {p[1][1]:.1f} A{r2} {r2} 0 0 0 {p[2][0]:.1f} {p[2][1]:.1f} L{p[3][0]:.1f} {p[3][1]:.1f} A{r1} {r1} 0 0 1 {p[0][0]:.1f} {p[0][1]:.1f} Z" fill="#13223e" stroke="{cols[k]}" stroke-width="1.8"/>')
        m = radians((a0 + a1) / 2)
        parts.append(f'<text x="{cx + 66 * cos(m):.1f}" y="{cy + 66 * sin(m) + 5:.1f}" fill="{cols[k]}" font-size="14" font-weight="700" text-anchor="middle">{n}</text>')
    for i, (n, k) in enumerate((("7", "hp"), ("8", "hp"), ("9", "sp"))):
        parts.append(f'<rect x="{cx - 20}" y="{194 + i * 30}" width="40" height="30" fill="#13223e" stroke="{cols[k]}" stroke-width="1.8"/><text x="{cx}" y="{214 + i * 30}" fill="{cols[k]}" font-size="14" font-weight="700" text-anchor="middle">{n}</text>')
    parts.append(f'<circle cx="{cx}" cy="192" r="5" fill="#0b1329" stroke="#e2e8f0" stroke-width="1.6"/>')
    parts.append('<text x="108" y="94" fill="#94a3b8" font-size="10" text-anchor="middle">Right</text><text x="240" y="94" fill="#94a3b8" font-size="10" text-anchor="middle">Left</text>')
    parts.append(_lines(204, 212, ["7, 8: hard palate", "behind the foramen"], colour=cols["hp"], size=9.8, step=14) + _lines(204, 272, ["9: soft palate"], colour=cols["sp"], size=9.8))
    parts.append(_lines(34, 212, ["1, 4: lip"], colour=cols["lip"], size=9.8) + _lines(34, 230, ["2, 5: alveolus"], colour=cols["alv"], size=9.8) + _lines(34, 248, ["3, 6: hard palate", "before the foramen"], colour=cols["hp"], size=9.8, step=14))
    parts.append(_lines(174, 312, ["Circle = incisive foramen level", "Shade the blocks that are cleft"], size=10, step=15, anchor="middle"))
    for i, (t, k) in enumerate((("Lip", "lip"), ("Alveolus", "alv"), ("Hard palate", "hp"))):
        parts.append(f'<rect x="362" y="{96 + i * 42}" width="48" height="42" fill="#13223e" stroke="{cols[k]}" stroke-width="1.8"/><rect x="410" y="{96 + i * 42}" width="48" height="42" fill="#13223e" stroke="{cols[k]}" stroke-width="1.8"/><text x="470" y="{121 + i * 42}" fill="{cols[k]}" font-size="10.5">{t}</text>')
    parts.append(f'<path d="M362 222 L458 222 L410 274 Z" fill="#13223e" stroke="{cols["sp"]}" stroke-width="1.8"/><text x="456" y="254" fill="{cols["sp"]}" font-size="10.5">Soft palate</text><text x="386" y="88" fill="#94a3b8" font-size="10" text-anchor="middle">Left</text><text x="434" y="88" fill="#94a3b8" font-size="10" text-anchor="middle">Right</text>')
    parts.append(_lines(447, 298, ["Simple to read, but difficult to", "write, type and communicate"], size=10, step=15, anchor="middle"))
    for i, (ch, k) in enumerate(zip("LAHSHAL", ("lip", "alv", "hp", "sp", "hp", "alv", "lip"))):
        parts.append(f'<rect x="{581 + i * 29}" y="96" width="27" height="34" rx="4" fill="#13223e" stroke="{cols[k]}" stroke-width="1.6"/><text x="{594.5 + i * 29}" y="119" fill="{cols[k]}" font-size="15" font-weight="700" text-anchor="middle">{ch}</text>')
    parts.append('<text x="624" y="88" fill="#94a3b8" font-size="10" text-anchor="middle">Right</text><text x="742" y="88" fill="#94a3b8" font-size="10" text-anchor="middle">Left</text>')
    parts.append(_lines(683, 160, ["Lip, Alveolus, Hard palate,", "Soft palate,", "Hard palate, Alveolus, Lip", "", "L--S---", "right lip and soft palate", "", "LA-S--L", "right lip, alveolus, soft palate", "and left lip"], step=17, size=10.6, anchor="middle"))
    parts.append(_card(24, 354, 252, 148, "DAVIS AND RITCHIE (1922)", ["I. Pre alveolar: lip only", "II. Post alveolar: hard and soft palate", "up to the alveolar ridge", "III. Alveolar: palate, ridge and lip", "", "I and III: unilateral, bilateral, median"], step=18))
    parts.append(_card(284, 354, 252, 148, "VEAU (1931)", ["1. Soft palate only", "2. Hard and soft palate, up to", "the incisive foramen", "3. Complete unilateral", "4. Complete bilateral"], step=18))
    parts.append(_card(544, 354, 252, 148, "FOGH ANDERSEN (1942)", ["1. Lip: single or double", "2. Lip and palate: single or double", "3. Palate, up to the", "incisive foramen"], step=18))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch36_stages():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "CLEFT LIP AND PALATE: FOUR STAGE MANAGEMENT (OAS p463-466)")]
    stages = [("STAGE ONE", "Birth to 18 months", ["Passive obturator", "Presurgical orthopaedics", "Lip closure", "Palate closure: 12-24 months"]),
              ("STAGE TWO", "18 months to 5 years", ["Primary dentition", "Adjust the obturator", "Eruption check, hygiene,", "restorations"]),
              ("STAGE THREE", "6 to 11 years", ["Mixed dentition", "Anterior crossbite: Z spring", "Buccal crossbite: quad helix", "or expansion screws"]),
              ("STAGE FOUR", "12 to 18 years", ["Permanent dentition", "Fixed appliance, face mask", "Prosthesis", "Long term retention"])]
    parts.append('<line x1="40" y1="74" x2="772" y2="74" stroke="#64748b" stroke-width="2"/>' + _arrow(760, 74, 790, 74, colour="#64748b"))
    for i, (t, age, rows) in enumerate(stages):
        x = 24 + i * 196
        parts.append(f'<circle cx="{x + 92}" cy="74" r="8" fill="#6d28d9" stroke="#ddd6fe" stroke-width="1.6"/><text x="{x + 92}" y="60" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">{age}</text>')
        parts.append(_card(x, 92, 184, 116, t, rows, step=18))
    parts.append(_panel(24, 222, 378, 170, "PRESURGICAL ORTHOPAEDICS"))
    seg = '<path d="{d}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>'
    for i, t in enumerate(("Bilateral: before", "after", "Unilateral: before", "after")):
        c = 72 + i * 94
        if i < 2:
            py = 264 if i == 0 else 280
            parts.append(seg.format(d=f"M{c - 28} 346 Q{c - 30} 308 {c - 15} 292", c="#94a3b8") + seg.format(d=f"M{c + 28} 346 Q{c + 30} 308 {c + 15} 292", c="#94a3b8"))
            parts.append(f'<ellipse cx="{c}" cy="{py}" rx="10" ry="7" fill="#fb7185"/>')
        else:
            d = f"M{c - 28} 346 Q{c - 34} 292 {c + 4} 268" if i == 2 else f"M{c - 28} 346 Q{c - 30} 288 {c + 2} 281"
            parts.append(seg.format(d=d, c="#fb7185") + seg.format(d=f"M{c + 28} 346 Q{c + 30} 312 {c + 19} 292", c="#94a3b8"))
        parts.append(f'<text x="{c}" y="368" fill="#cbd5e1" font-size="10" text-anchor="middle">{t}</text>')
    parts.append('<text x="213" y="384" fill="#fda4af" font-size="10" text-anchor="middle">Red: displaced premaxilla or greater segment, moved back into the arch</text>')
    parts.append(_card(418, 222, 184, 170, "LIP CLOSURE", ["Early school: within 45 days", "Late school: after the dentition", "is complete", "", "Millard's rule of ten:", "10 weeks, 10 pounds,", "10 grams% hemoglobin"], step=18, stroke="#f59e0b", colour="#fbbf24"))
    parts.append(_card(612, 222, 184, 170, "OBTURATOR", ["False roof for suckling", "Less choking and air intake", "Prevents arch collapse", "", "Cold cure acrylic", "Clasps or wire wings with", "micropore tape"], step=18))
    parts.append(_card(24, 406, 378, 96, "PROBLEMS", ["Dental: missing laterals, extra teeth, crossbite, crowding", "Esthetic: lip and nose deformity", "Hearing and speech: middle ear disorders", "Psychological: social and academic difficulty"], step=17))
    parts.append(_card(418, 406, 378, 96, "WHY LONG TERM RETENTION", ["1. Inadequate bone support", "2. Absence of some teeth", "3. Stretched scar tissue"], step=19))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch37_minor():
    root = '<path d="M{a} 118 Q{b} 96 {c} 118 L{d} 196 Q{b} 244 {e} 196 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "MINOR SURGICAL ORTHODONTIC PROCEDURES (OAS p467-472)"),
             _panel(24, 48, 252, 268, "UNCOVERING AN IMPACTED CANINE"), _panel(284, 48, 252, 268, "CORTICOTOMY"), _panel(544, 48, 252, 268, "PERICISION")]
    # impacted canine
    parts.append('<path d="M36 100 L264 100 L264 196 Q150 206 36 196 Z" fill="#101a33" stroke="#64748b" stroke-width="1.2"/>')
    for xx, w in ((40, 34), (76, 32), (186, 34), (222, 36)):
        parts.append(f'<path d="M{xx + 5} 204 L{xx + w / 2} 118 L{xx + w - 5} 204 Z" fill="#13223e" stroke="#94a3b8" stroke-width="1.2"/>' + _front_crown(xx, 206, w, 40))
        parts.append(f'<rect x="{xx + w / 2 - 6}" y="222" width="12" height="10" rx="2" fill="#94a3b8"/>')
    parts.append('<line x1="34" y1="227" x2="266" y2="227" stroke="#94a3b8" stroke-width="2"/>')
    parts.append('<g transform="rotate(-14 146 150)"><path d="M136 158 L146 84 L156 158 Z" fill="#2e1065" stroke="#fbbf24" stroke-width="1.6"/><path d="M130 160 Q146 148 162 160 L160 184 L146 200 L132 184 Z" fill="#2e1065" stroke="#fbbf24" stroke-width="1.6"/></g>')
    parts.append('<circle cx="150" cy="178" r="5" fill="#34d399"/><path d="M150 182 L147 227" stroke="#34d399" stroke-width="2" stroke-dasharray="4,2"/>')
    parts.append(_lines(150, 266, ["Bone removed to the maximum height of", "contour; button and ligature wire (green)", "tightened at regular intervals"], anchor="middle", size=10.2, step=15))
    # corticotomy
    for k in range(4):
        x = 308 + k * 54
        parts.append(root.format(a=x + 6, b=x + 21, c=x + 36, d=x + 40, e=x + 2))
    for k in range(3):
        parts.append(f'<line x1="{356 + k * 54}" y1="92" x2="{356 + k * 54}" y2="182" stroke="#fb7185" stroke-width="2.6" stroke-dasharray="6,3"/>')
    parts.append('<line x1="306" y1="92" x2="514" y2="92" stroke="#fb7185" stroke-width="2.6" stroke-dasharray="6,3"/>')
    parts.append(_lines(410, 256, ["Interdental cuts parallel to the long axes,", "joined by a horizontal cut above the apices", "Do not totally separate the units"], anchor="middle", size=10.2, step=15))
    # pericision
    parts.append('<path d="M650 84 Q672 74 694 84 L700 132 L686 240 Q672 252 658 240 L644 132 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/>')
    parts.append('<path d="M570 240 L570 176 Q610 168 644 174 L656 240 Z" fill="#101a33" stroke="#94a3b8" stroke-width="1.4"/><path d="M774 240 L774 176 Q734 168 700 174 L688 240 Z" fill="#101a33" stroke="#94a3b8" stroke-width="1.4"/>')
    parts.append('<path d="M570 160 Q620 152 640 126 L646 172 Q610 164 570 172 Z" fill="#fda4af" opacity="0.55"/><path d="M774 160 Q724 152 704 126 L698 172 Q734 164 774 172 Z" fill="#fda4af" opacity="0.55"/>')
    parts.append('<path d="M712 74 L722 78 L701 190 L696 188 Z" fill="#cbd5e1" stroke="#7dd3fc" stroke-width="1.2"/>')
    parts.append('<path d="M712 174 L742 174 M712 190 L742 190" stroke="#fbbf24" stroke-width="1.5"/><text x="743" y="198" fill="#fbbf24" font-size="10.5">2 mm</text><text x="578" y="206" fill="#94a3b8" font-size="10">Bone</text><text x="730" y="92" fill="#7dd3fc" font-size="10">Scalpel</text>')
    parts.append(_lines(670, 268, ["Through the sulcus, 2 mm apical to the crest", "Cuts trans-septal and alveolar crestal fibres", "after correction of rotations"], anchor="middle", size=10.2, step=15))
    parts.append(_card(24, 328, 252, 174, "IMPACTED TOOTH: 5 STEPS", ["1. Location: tube shift or right angle", "2. Favourable: apex near normal", "3. Space: remove deciduous canine", "4. Excise soft tissue and bone", "5. Attachment: crown with hook,", "celluloid crown, bracket or button"], step=20))
    parts.append(_card(284, 328, 252, 174, "FRENECTOMY", ["Thick, fleshy, fibrous frenum", "Excise totally to the bone level", "Remove palatal fibrous tissue", "Clear the inter-maxillary suture", "Undermine the lip mucosa", "After closure: less scar risk"], step=20))
    parts.append(_card(544, 328, 252, 174, "MAJOR PROCEDURES", ["Orthognathic surgery", "Cosmetic surgery", "Cleft lip and palate corrections", "Surgical assisted rapid", "maxillary expansion"], step=22))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch37_orthognathic():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "ORTHOGNATHIC SURGERY: STEPS AND PROCEDURES (OAS p472-478)")]
    steps = (["1. Diagnosis"], ["2. Pre-surgical", "Never over 1 year"], ["3. Mock surgery", "Occlusal splint"], ["4. Surgery", "Fixation 6-8 weeks"], ["5. Post-surgical", "4-6 months"])
    for i, t in enumerate(steps):
        x = 24 + i * 157
        parts.append(_flow_box(x, 46, 142, 40, t, fill="#2e1065", colour="#ddd6fe", size=10.6))
        if i < 4:
            parts.append(_arrow(x + 143, 66, x + 156, 66))
    cut = 'fill="none" stroke="#fb7185" stroke-width="2.6" stroke-dasharray="6,3"'
    cells = (("SAGITTAL SPLIT: SET BACK", f'<path d="M18 48 L36 66 L44 84" {cut}/>', (98, 88, 66, 88), ["Mandibular prognathism"]),
             ("SAGITTAL SPLIT: ADVANCE", f'<path d="M18 48 L36 66 L44 84" {cut}/>', (62, 88, 94, 88), ["Mandibular retrognathism"]),
             ("LE FORT I: ADVANCE", f'<path d="M28 36 L98 36" {cut}/>', (58, 46, 90, 46), ["Maxillary hypoplasia"]),
             ("LE FORT I: IMPACT", f'<path d="M28 36 L98 36" {cut}/>', (70, 54, 70, 24), ["Vertical maxillary excess"]),
             ("ANTERIOR SEGMENTAL", f'<path d="M68 28 L68 58 M68 64 L68 86 L98 86" {cut}/>', (96, 47, 74, 47), ["Maxillary or bimaxillary protrusion"]),
             ("GENIOPLASTY", f'<path d="M66 100 L98 84" {cut}/>', (82, 101, 112, 101), ["Horizontal chin deficiency"]),
             ("OPEN BITE, CLASS III", f'<path d="M18 48 L36 66 L44 84" {cut}/>', (92, 94, 66, 72), ["Body moved up and back"]),
             ("DEEP BITE", f'<path d="M66 64 L66 84 L98 84" {cut}/>', (78, 68, 96, 82), ["Lower segment down, forward"]))
    for i, (t, d, ar, rows) in enumerate(cells):
        x, y = 24 + (i % 4) * 196, 98 + (i // 4) * 160
        parts.append(_panel(x, y, 184, 152, t))
        parts.append(_jaw_profile(x + 34, y + 26) + f'<g transform="translate({x + 34},{y + 26})">' + d + _arrow(*ar) + '</g>')
        parts.append(_lines(x + 92, y + (136 if len(rows) > 1 else 144), rows, anchor="middle", size=9.8, step=11))
    parts.append(_card(24, 420, 378, 84, "PRE-SURGICAL ORTHODONTICS", ["Align teeth; co-ordinate the arches; correct incisor inclination", "Decompensate: teeth back over their supporting bone", "Not meant to make the occlusion ideal"], step=17))
    parts.append(_card(418, 420, 378, 84, "RECORDS", ["Burstone and quadrilateral analyses; frontal cephalogram", "Periapical, panoramic, submento-vertex views", "Study models, TMJ, medical and psychological evaluation"], step=17))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch38_relapse():
    import math
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "RETENTION AND RELAPSE (OAS p479-484)"), _panel(24, 48, 378, 270, "SIX DESTABILIZING FACTORS")]
    cx, cy = 213, 192
    names = (("Persistent", "etiology"), ("Erupting", "third molar"), ("Stretched", "fibres"), ("Muscle", "imbalance"), ("Continued", "growth"), ("Unstable", "occlusion"))
    for k, nm in enumerate(names):
        a = math.radians(-90 + 60 * k)
        x, y = cx + 128 * math.cos(a), cy + 88 * math.sin(a)
        parts.append(f'<line x1="{cx + 42 * math.cos(a):.1f}" y1="{cy + 30 * math.sin(a):.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#8b5cf6" stroke-width="1.6"/>')
        parts.append(_flow_box(round(x - 48, 1), round(y - 18, 1), 96, 36, list(nm)))
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="36" fill="#2e1065" stroke="#a78bfa" stroke-width="1.8"/><text x="{cx}" y="{cy + 4}" fill="#ddd6fe" font-size="12" font-weight="700" text-anchor="middle">RELAPSE</text>')
    parts.append(_panel(418, 48, 378, 270, "FIBRES AND RETENTION TIME"))
    x0, u = 440, 6.0
    parts.append(f'<rect x="{x0}" y="96" width="{4 * u}" height="20" rx="4" fill="#34d399"/><text x="{x0 + 4 * u + 8}" y="110" fill="#cbd5e1" font-size="10.6">Principal fibres: about 4 weeks</text>')
    parts.append(f'<rect x="{x0}" y="130" width="{40 * u}" height="20" rx="4" fill="#f59e0b"/><text x="{x0 + 20 * u}" y="144" fill="#0b1329" font-size="10.6" font-weight="700" text-anchor="middle">Gingival fibres: up to 40 weeks</text>')
    parts.append(f'<path d="M{x0} 162 L{x0 + 330} 162" stroke="#64748b" stroke-width="1.2"/>' + "".join(f'<path d="M{x0 + w * u} 158 L{x0 + w * u} 166" stroke="#64748b" stroke-width="1.2"/><text x="{x0 + w * u}" y="178" fill="#94a3b8" font-size="9.6" text-anchor="middle">{w}</text>' for w in (0, 10, 20, 30, 40, 50)) + f'<text x="{x0 + 330}" y="178" fill="#94a3b8" font-size="9.6" text-anchor="middle">weeks</text>')
    parts.append(_flow_box(440, 198, 130, 44, ["Full-time retention", "4-5 months"], stroke="#34d399") + _arrow(572, 220, 594, 220) + _flow_box(596, 198, 178, 44, ["Reduced basis for a", "further 7-8 months"], stroke="#f59e0b"))
    parts.append(_lines(607, 270, ["Skeletal cases: retain until active growth is completed", "Slide from centric: not more than 1.5-2 mm"], anchor="middle", size=10.6, step=18))
    parts.append(_panel(24, 330, 252, 174, "RALEIGH WILLIAMS KEYS"))
    for k, (dx, r) in enumerate(((-54, 14), (-26, 9), (-8, 3), (10, -3), (28, -9), (56, -14))):
        w = 15 if k in (0, 5) else 11
        x = 150 + dx
        parts.append(f'<path d="M{x - w / 2} 372 L{x + w / 2} 372 L{x + w / 2 - 1} 396 L{x} 440 L{x - w / 2 + 1} 396 Z" fill="#13223e" stroke="{"#fbbf24" if k in (0, 5) else "#e2e8f0"}" stroke-width="1.4" transform="rotate({r} {x} 384)"/>')
    parts.append(_lines(150, 460, ["Roots diverge; canine apex distal to crown", "Incisal edge on the A-P line or 1 mm ahead", "Slenderize as needed"], anchor="middle", size=9.8, step=14))
    parts.append(_card(284, 330, 252, 174, "SCHOOLS", ["Occlusion: Kingsley", "Apical base: Lundstrom,", "McCauley, Nance", "Mandibular incisor: Grieves, Tweed", "Musculature: Rojers", "", "Theorems: Riedel 9, Moyers 10th"], step=19))
    parts.append(_card(544, 330, 252, 174, "TYPES OF RETENTION", ["NONE: anterior crossbite,", "serial extraction", "SHORT TERM: deep bite,", "extraction cases, Class I spacing", "PERMANENT: midline diastema,", "severe rotation, expansion without", "good occlusion, cleft arches"], step=19))
    parts.append('</svg>')
    return "".join(parts)


def _ret_arch(cx, top, n=5):
    """Upper arch in occlusal view: teeth on a parabola, returns (svg, points by side)."""
    out, pts = [], {}
    pos = ((9, 2, 15, 11), (25, 8, 14, 11), (39, 20, 13, 13), (49, 38, 14, 13), (56, 56, 15, 14), (62, 78, 20, 20), (65, 101, 20, 20))
    for s in (1, -1):
        for k, (dx, dy, w, h) in enumerate(pos):
            x, y = cx + s * dx, top + dy
            pts[(s, k + 1)] = (x, y)
            out.append(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.4"/>')
    return "".join(out), pts


def _svg_ch38_retainers():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "RETAINERS (OAS p484-490)")]
    wire = 'fill="none" stroke="#f59e0b" stroke-width="2.4"'
    for i, t in enumerate(("HAWLEY'S (1920)", "BEGG WRAP-AROUND", "CANINE TO CANINE", "BAND AND SPUR")):
        x = 24 + i * 196
        c = x + 92
        parts.append(_panel(x, 48, 184, 236, t))
        svg, p = _ret_arch(c, 92)
        if i < 2:
            parts.append(f'<path d="M{c - 52} 196 L{c - 42} 134 Q{c - 28} 106 {c} 102 Q{c + 28} 106 {c + 42} 134 L{c + 52} 196 Q{c} 172 {c - 52} 196 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.4"/>')
        parts.append(svg)
        if i == 0:
            parts.append(f'<path d="M{c - 38} 124 L{c - 52} 118 Q{c - 58} 104 {c - 47} 104 Q{c - 28} 84 {c} 83 Q{c + 28} 84 {c + 47} 104 Q{c + 58} 104 {c + 52} 118 L{c + 38} 124" {wire}/>')
            parts.append("".join(f'<path d="M{c + s * 50} 160 L{c + s * 76} 160 L{c + s * 76} 181 L{c + s * 50} 181" {wire}/>' for s in (1, -1)))
        elif i == 1:
            parts.append(f'<path d="M{c - 46} 196 Q{c - 64} 214 {c - 79} 196 L{c - 74} 160 Q{c - 64} 118 {c - 48} 104 Q{c - 28} 84 {c} 83 Q{c + 28} 84 {c + 48} 104 Q{c + 64} 118 {c + 74} 160 L{c + 79} 196 Q{c + 64} 214 {c + 46} 196" {wire}/>')
        elif i == 2:
            parts.append(f'<path d="M{c - 31} 118 Q{c - 20} 106 {c} 102 Q{c + 20} 106 {c + 31} 118" {wire}/>' + "".join(f'<circle cx="{c + s * 32}" cy="117" r="4.5" fill="#34d399"/>' for s in (1, -1)))
        else:
            tx, ty = p[(1, 2)]
            parts.append(f'<ellipse cx="{tx}" cy="{ty}" rx="9" ry="7.5" fill="none" stroke="#fbbf24" stroke-width="2.6"/><path d="M{tx + 2} {ty - 8} L{tx + 18} {ty + 3}" stroke="#fb7185" stroke-width="3"/><path d="M{tx - 3} {ty + 7} L{tx - 19} {ty + 1}" stroke="#fb7185" stroke-width="3"/>')
        parts.append(_lines(c, 230, [["Molar clasps; short labial bow", "from canine to canine", "Cross-over wire behind the canine"], ["Wire curves around the last", "erupted molar into the acrylic", "No cross-over wire"], ["Bonded: steel or blue Elgiloy", "Banded: thick wire soldered", "to canine bands"], ["One moved tooth is banded", "Spurs overlap the neighbours:", "one labial, one lingual (rotation)"]][i], anchor="middle", size=9.8, step=16))
    parts.append(_card(24, 298, 252, 206, "GOOD RETAINER (GRABER)", ["1. Retains all moved teeth", "2. Permits functional forces", "3. Self-cleansing", "4. Inconspicuous", "", "Remove-and-reinsert: removable", "Bonded or banded: fixed"], step=22))
    parts.append(_card(284, 298, 252, 206, "OTHER REMOVABLE TYPES", ["Spring aligner: lower rotations", "Wrap around: weak periodontium", "Kesling positioner (1945):", "speech and TMJ problems", "Invisible: thin sheet, Biostar", "", "Bow soldered to Adam's clasp:", "no space opens"], step=20))
    parts.append(_card(544, 298, 252, 206, "RETAINING EACH MALOCCLUSION", ["CLASS II: headgear, activator, bionator", "CLASS III: chin cap, reverse activator,", "FR 3, Class III bionator", "DEEP BITE: upper plate touching the", "lower anteriors", "OPEN BITE: high pull headgear", "or posterior bite blocks"], step=22))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch39_joining():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             _title(820, "SOLDERING AND SPOT WELDING (OAS p491-495)"), _panel(24, 48, 378, 236, "SOLDER JOINTS"), _panel(418, 48, 378, 236, "SPOT WELDING CIRCUIT")]
    w = 'fill="none" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"'
    for i, (t, col) in enumerate((("Point contact", "#fb7185"), ("Wrapped wire", "#34d399"), ("Long joint", "#34d399"))):
        c = 86 + i * 126
        parts.append(f'<path d="M{c - 42} 150 L{c + 42} 150" {w}/>')
        if i == 0:
            parts.append(f'<path d="M{c} 94 L{c} 146" {w}/><circle cx="{c}" cy="148" r="7" fill="#f59e0b" opacity="0.85"/>')
        elif i == 1:
            parts.append(f'<path d="M{c - 12} 94 L{c - 12} 150 Q{c - 12} 164 {c - 5} 158 L{c - 3} 144 Q{c + 1} 136 {c + 4} 146 L{c + 6} 158 Q{c + 11} 164 {c + 13} 148" {w}/><rect x="{c - 20}" y="140" width="40" height="20" rx="8" fill="#f59e0b" opacity="0.5"/>')
        else:
            parts.append(f'<path d="M{c - 30} 94 L{c - 30} 130 Q{c - 30} 143 {c - 18} 143 L{c + 34} 143" {w}/><rect x="{c - 24}" y="138" width="60" height="16" rx="6" fill="#f59e0b" opacity="0.5"/>')
        parts.append(f'<text x="{c}" y="190" fill="{col}" font-size="11" font-weight="700" text-anchor="middle">{t}</text>')
        parts.append(_lines(c, 208, [["Inadequate", "strength"], ["Best type", "of joint"], ["Longer area,", "stronger"]][i], anchor="middle", size=10.2, step=14))
    parts.append(_lines(213, 252, ["Assembly gap about 0.5 mm; investment gap about 0.13 mm", "Orange = solder"], anchor="middle", size=10.4, step=16))
    parts.append(_flow_box(434, 128, 56, 44, ["A/C", "supply"]) + _arrow(491, 150, 511, 150) + _flow_box(513, 120, 100, 60, ["Step-down", "transformer:", "low V, high A"], fill="#2e1065", colour="#ddd6fe"))
    parts.append('<path d="M613 132 L640 132 L640 88 L712 88 L712 100 M613 168 L640 168 L640 212 L712 212 L712 200" fill="none" stroke="#7dd3fc" stroke-width="2"/>')
    parts.append('<path d="M696 100 L728 100 L728 126 L718 142 L706 142 L696 126 Z" fill="#b45309" stroke="#fbbf24" stroke-width="1.4"/><path d="M696 200 L728 200 L728 174 L718 158 L706 158 L696 174 Z" fill="#b45309" stroke="#fbbf24" stroke-width="1.4"/>')
    parts.append('<rect x="660" y="143" width="104" height="7" fill="#cbd5e1"/><rect x="660" y="150" width="104" height="7" fill="#94a3b8"/><ellipse cx="712" cy="150" rx="8" ry="5" fill="#fb7185"/>')
    parts.append(_arrow(748, 104, 748, 132) + _arrow(748, 196, 748, 168) + '<text x="756" y="114" fill="#6ee7b7" font-size="9.6">Press</text>')
    parts.append(_lines(607, 244, ["Copper electrodes (orange) heat, hold, press and cool", "Current: not more than 1/10th of a second", "Longer: carbides precipitate, weld decay"], anchor="middle", size=10.4, step=15))
    parts.append(_card(24, 298, 252, 184, "FLUX AND ANTI-FLUX", ["Borax glass 55%", "Boric acid 35%", "Silica 10%", "Fluoride flux: boric acid and", "potassium fluoride 1:1", "Anti-flux: lead pencil, graphite,", "iron rouge"], step=20))
    parts.append(_card(284, 298, 252, 184, "SEVEN STEPS OF SOLDERING", ["1. Clean the surfaces", "2. Assemble", "3. Select solder and flux", "4. Select the joint", "5. Apply flux", "6. Heat, add solder", "7. Quench in water"], step=20))
    parts.append(_card(544, 298, 252, 184, "REMEMBER", ["Below 450 C: soldering", "Above 450 C: brazing", "Reducing flame", "Never polish the joint", "Broad electrode: thin material", "Narrow electrode: thick material"], step=22))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch39_models():
    import math
    parts = [_SVG_OPEN.format(w=820, h=540), '<rect width="820" height="540" fill="#0b1329" rx="12"/>',
             _title(820, "TRIMMED STUDY MODELS (OAS p496-499)"), _panel(24, 48, 378, 330, "MAXILLARY CAST"), _panel(418, 48, 378, 330, "MANDIBULAR CAST")]
    # back edge at y=330; buccal cuts drawn at the true angle to the back
    for upper, cx, ang in ((True, 213, 65), (False, 607, 60)):
        run = 150 / math.tan(math.radians(ang))
        hb = 138                      # half width where the buccal cut would meet the back
        ph = 34                       # height of the posterior cut
        # posterior cut: 115 degrees to the back (interior angle at the heel)
        hx = hb - ph / math.tan(math.radians(ang)) - ph / math.tan(math.radians(65)) + 2
        yb = 330
        cut_x, cut_y = hb - ph / math.tan(math.radians(ang)), yb - ph
        fx, fy = hb - run, yb - 150
        if upper:
            tip = fy - fx * math.tan(math.radians(30))
            front = f'L{cx - fx:.1f} {fy} L{cx} {tip:.1f} L{cx + fx:.1f} {fy}'
        else:
            tip = fy - 42
            front = f'L{cx - fx:.1f} {fy} Q{cx} {fy - 84} {cx + fx:.1f} {fy}'
        parts.append(f'<path d="M{cx - hx:.1f} {yb} L{cx - cut_x:.1f} {cut_y} {front} L{cx + cut_x:.1f} {cut_y} L{cx + hx:.1f} {yb} Z" fill="#101a33" stroke="#e2e8f0" stroke-width="2"/>')
        parts.append(f'<path d="M{cx + cut_x:.1f} {cut_y} L{cx + hb} {yb} L{cx + hx:.1f} {yb}" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,3"/>')
        parts.append(f'<g transform="translate({cx},{tip + 26:.1f}) scale(0.92,1.14) translate({-cx},0)">' + _ret_arch(cx, 0)[0] + '</g>')
        parts.append(f'<line x1="{cx}" y1="{tip:.1f}" x2="{cx}" y2="{yb}" stroke="#64748b" stroke-width="1" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{cx + 122}" y="{yb - 64}" fill="#fbbf24" font-size="12" font-weight="700">{ang}&#176;</text><path d="M{cx + 120} {yb - 60} L{cx + hb - 13} {yb - 8}" stroke="#fbbf24" stroke-width="1"/>')
        if upper:
            parts.append(f'<text x="{cx + 62}" y="{tip + 6:.1f}" fill="#fbbf24" font-size="12" font-weight="700">30&#176; to the back</text>')
            parts.append(_lines(cx, 354, ["Anterior cuts meet at the midline and reach the midline", "of the canine; posterior cuts flush with the lower"], anchor="middle", size=10.2, step=14))
        else:
            parts.append(f'<text x="{cx + 62}" y="{tip + 2:.1f}" fill="#fbbf24" font-size="12" font-weight="700">Curve, 5-6 mm</text><text x="{cx - 166}" y="{yb - 60}" fill="#fbbf24" font-size="12" font-weight="700">115&#176;</text><path d="M{cx - 150} {yb - 55} L{cx - hx + 4:.1f} {yb - 4}" stroke="#fbbf24" stroke-width="1"/>')
            parts.append(_lines(cx, 354, ["Posterior cut 13-15 mm; 5 mm of plaster behind the last tooth", "Back perpendicular to the midline, 90 degrees to the base"], anchor="middle", size=10.2, step=14))
    parts.append(_card(24, 390, 252, 134, "PARTS", ["Anatomic: teeth and soft tissue", "Artistic: plaster base", "Ratio 3:1", "Bases parallel to the occlusal plane"], step=22))
    parts.append(_card(284, 390, 252, 134, "IMPRESSION", ["High flange tray, 3 mm clearance", "Alginate; patient upright", "Hard palate, not soft palate", "Disinfect, then rinse"], step=22))
    parts.append(_card(544, 390, 252, 134, "FINISH", ["Base sets 30-60 minutes", "Fine sand paper, keep the edges", "Soap solution one hour", "Warm rinse, dry, buff"], step=22))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch39_acrylic():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             _title(820, "ACRYLIZATION OF THE BASE PLATE (OAS p500-502)")]
    top = (["Trim nodules,", "fill pores"], ["Soak the cast", "10-15 minutes"], ["Cold mould seal,", "camel hair brush"], ["Fix wires: sticky", "wax or plaster"])
    for i, t in enumerate(top):
        x = 24 + i * 196
        parts.append(_flow_box(x, 50, 172, 44, t, size=11))
        if i < 3:
            parts.append(_arrow(x + 173, 72, x + 194, 72))
    parts.append(_elbow(698, 94, 213, 116) + _elbow(698, 94, 607, 116))
    parts.append(_panel(24, 116, 378, 190, "SALT AND PEPPER METHOD") + _panel(418, 116, 378, 190, "SINGLE MIX METHOD"))
    parts.append('<path d="M50 286 L58 216 Q72 152 124 150 Q176 152 190 216 L198 286 Z" fill="#101a33" stroke="#e2e8f0" stroke-width="1.8"/><path d="M124 150 L124 286 M55 224 L193 224" stroke="#8b5cf6" stroke-width="1.6" stroke-dasharray="5,3"/>')
    for n, x, y in ((1, 96, 200), (2, 152, 200), (3, 90, 260), (4, 158, 260)):
        parts.append(f'<text x="{x}" y="{y}" fill="#fbbf24" font-size="15" font-weight="700" text-anchor="middle">{n}</text>')
    parts.append(_lines(214, 162, ["Four segments, one at a time", "Segment parallel to the floor", "Powder, then monomer until", "saturated; repeat", "", "Uneven thickness, slow,", "high risk of porosity"], size=10.6, step=18))
    parts.append('<path d="M446 196 Q500 262 554 196 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><path d="M462 206 Q500 240 538 206 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.3"/><path d="M514 206 L556 148" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>')
    parts.append(_lines(500, 262, ["Polymer and monomer", "in a porcelain cup"], anchor="middle", size=10.4, step=15))
    parts.append(_lines(584, 162, ["Mix to a stringy consistency", "Transfer to the cast", "Adapt with a finger moistened", "with monomer", "Remove excess with a", "Lecron's carver"], size=10.6, step=18))
    parts.append(_elbow(213, 306, 112, 330) + _elbow(607, 306, 112, 330))
    parts.append(_flow_box(24, 330, 176, 50, ["Pressure pot 10 minutes or more", "(or hot water 20 minutes)"], stroke="#34d399", colour="#6ee7b7") + _arrow(201, 355, 221, 355) + _flow_box(223, 330, 176, 50, ["Trim, keeping it wet", "to avoid heat distortion"], stroke="#34d399", colour="#6ee7b7") + _arrow(400, 355, 420, 355) + _flow_box(422, 330, 176, 50, ["Fine sand paper"], stroke="#34d399", colour="#6ee7b7") + _arrow(599, 355, 619, 355) + _flow_box(621, 330, 175, 50, ["French chalk and pumice", "on a rag wheel"], stroke="#34d399", colour="#6ee7b7"))
    parts.append(_card(24, 392, 378, 64, "HEAT CURE", ["More stable, minimal porosity; time consuming", "Wax up, flask, dewax, acrylize"], step=15))
    parts.append(_card(418, 392, 378, 64, "THERMOPLASTIC SHEET", ["Biostar machine, 220 degrees C, vacuum", "Uniform thickness, minimum polishing"], step=15))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch40_basis():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             _title(820, "MOLECULAR BASIS OF INHERITANCE (OAS p504-506)"), _panel(24, 48, 252, 260, "DNA: A STEP LADDER"), _panel(284, 48, 512, 260, "SOLENOID MODEL: FOUR LEVELS OF COILING")]
    cols = {"A": "#f59e0b", "T": "#34d399", "G": "#fb7185", "C": "#7dd3fc"}
    for k, (a, b) in enumerate((("A", "T"), ("G", "C"), ("T", "A"), ("C", "G"))):
        y = 96 + k * 38
        parts.append(f'<rect x="72" y="{y}" width="22" height="18" rx="3" fill="#2e1065" stroke="#a78bfa" stroke-width="1.3"/><rect x="206" y="{y}" width="22" height="18" rx="3" fill="#2e1065" stroke="#a78bfa" stroke-width="1.3"/>')
        parts.append(f'<rect x="96" y="{y + 1}" width="48" height="16" rx="3" fill="{cols[a]}"/><rect x="156" y="{y + 1}" width="48" height="16" rx="3" fill="{cols[b]}"/><path d="M146 {y + 9} L154 {y + 9}" stroke="#e2e8f0" stroke-width="2" stroke-dasharray="2,2"/><text x="120" y="{y + 13}" fill="#0b1329" font-size="11" font-weight="700" text-anchor="middle">{a}</text><text x="180" y="{y + 13}" fill="#0b1329" font-size="11" font-weight="700" text-anchor="middle">{b}</text>')
        if k < 3:
            parts.append(f'<circle cx="83" cy="{y + 28}" r="7" fill="#64748b"/><circle cx="217" cy="{y + 28}" r="7" fill="#64748b"/>')
    parts.append(_lines(150, 256, ["Purple: deoxyribose sugar. Grey: phosphate", "A adenine, T thymine, G guanine, C cytosine", "Dashed: weak hydrogen bond"], anchor="middle", size=9.8, step=15))
    # four coiling levels
    def wave(x0, y0, amp, n, w, ph):
        p = f'M{x0} {y0} '
        for j in range(n):
            s = 1 if (j + ph) % 2 else -1
            p += f'Q{x0 + (j + 0.5) * w} {y0 + s * amp} {x0 + (j + 1) * w} {y0} '
        return p
    parts.append(f'<path d="{wave(304, 150, 26, 5, 18, 0)}" fill="none" stroke="#a78bfa" stroke-width="2.4"/><path d="{wave(304, 150, 26, 5, 18, 1)}" fill="none" stroke="#34d399" stroke-width="2.4"/>')
    for j in range(3):
        cx = 440 + j * 34
        parts.append(f'<circle cx="{cx}" cy="150" r="12" fill="#13223e" stroke="#fbbf24" stroke-width="1.6"/><path d="M{cx - 17} 158 Q{cx - 8} 132 {cx + 2} 150 Q{cx + 8} 168 {cx + 17} 142" fill="none" stroke="#a78bfa" stroke-width="2.2"/>')
    for j in range(14):
        parts.append(f'<circle cx="{566 + j * 6.4:.1f}" cy="{138 + (j % 3) * 12}" r="7" fill="#2e1065" stroke="#fbbf24" stroke-width="1.2"/>')
    parts.append('<path d="M700 122 Q716 134 722 150 Q716 166 700 178 M756 122 Q738 134 734 150 Q738 166 756 178" fill="none" stroke="#a78bfa" stroke-width="13" stroke-linecap="round"/><ellipse cx="728" cy="150" rx="9" ry="7" fill="#fbbf24"/>')
    for x in (400, 538, 668):
        parts.append(_arrow(x, 150, x + 18, 150))
    for x, t in ((349, ["Primary", "DNA duplex", "coils"]), (474, ["Secondary", "around histones:", "nucleosomes"]), (608, ["Tertiary", "chromatin", "fibres"]), (728, ["Quaternary", "chromatic loops:", "chromosome"])):
        parts.append(_lines(x, 210, t, anchor="middle", size=10.4, step=16))
    parts.append(_lines(540, 278, ["Gene = 300 to 1000 nucleotide pairs. DNA to mRNA: transcription. To protein: translation"], anchor="middle", size=10.4))
    parts.append(_card(24, 322, 252, 160, "CHROMOSOMES IN MAN", ["46 = 23 pairs", "44 autosomes + 2 sex", "Male XY, female XX", "Gametes 23, haploid", "Tjio and Levan, 1956"], step=22))
    parts.append(_card(284, 322, 252, 160, "NUMERICAL DISORDERS", ["Polyploidy: extra full set", "Monosomy: one autosome missing", "Trisomy: one chromosome added", "Klinefelter: male, additional X", "Turner: female, one X missing"], step=22))
    parts.append('<rect x="544" y="322" width="252" height="160" rx="8" fill="#13223e" stroke="#8b5cf6" stroke-width="1.3"/><text x="670" y="342" fill="#c4b5fd" font-size="11.5" font-weight="700" text-anchor="middle">STRUCTURAL DISORDERS</text>')
    parts.append('<rect x="566" y="360" width="12" height="44" rx="6" fill="#a78bfa"/><rect x="566" y="404" width="12" height="22" rx="6" fill="#34d399"/><rect x="590" y="372" width="12" height="32" rx="6" fill="#34d399"/><rect x="590" y="404" width="12" height="22" rx="6" fill="#a78bfa"/>')
    parts.append('<rect x="654" y="360" width="12" height="40" rx="6" fill="#a78bfa"/><rect x="654" y="404" width="12" height="22" rx="6" fill="none" stroke="#fb7185" stroke-width="1.4" stroke-dasharray="3,2"/><circle cx="748" cy="394" r="22" fill="none" stroke="#a78bfa" stroke-width="10"/>')
    for x, a in ((584, "Translocation"), (660, "Deletion"), (748, "Ring")):
        parts.append(f'<text x="{x}" y="450" fill="#cbd5e1" font-size="10.4" text-anchor="middle">{a}</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch40_ortho():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>',
             _title(820, "GENETICS IN ORTHODONTICS (OAS p505-508)")]
    pats = (("REPETITIVE", [["a"], ["a", "n"], ["a", "a"]], ["Same deviation in the immediate", "family and its progenitors"]),
            ("DISCONTINUOUS", [["a"], ["n", "n"], ["n", "a"]], ["Reappears over generations", "but not continuously"]),
            ("VARIABLE", [["a"], ["b", "n"], ["n", "c"]], ["Different but related", "types of malocclusion"]))
    fill = {"a": "#8b5cf6", "n": "#13223e", "b": "#f59e0b", "c": "#34d399"}
    for i, (t, rows, cap) in enumerate(pats):
        x = 24 + i * 260
        c = x + 126
        parts.append(_panel(x, 48, 252, 206, t))
        parts.append(f'<path d="M{c} 98 L{c} 120 M{c - 40} 120 L{c + 40} 120 M{c - 40} 120 L{c - 40} 140 M{c + 40} 120 L{c + 40} 140 M{c - 40} 150 L{c - 40} 178 M{c + 40} 150 L{c + 40} 178" stroke="#64748b" stroke-width="1.6" fill="none"/>')
        for r, row in enumerate(rows):
            for k, v in enumerate(row):
                xx = c if len(row) == 1 else c + (-40, 40)[k]
                parts.append(f'<circle cx="{xx}" cy="{88 + r * 50}" r="12" fill="{fill[v]}" stroke="#e2e8f0" stroke-width="1.5"/>')
        parts.append(_lines(c, 224, cap, anchor="middle", size=10.4, step=15))
    parts.append(_panel(24, 266, 252, 216, "BUTLER'S FIELD THEORY"))
    x = 40
    for w, col, n in ((22, "#34d399", "1"), (18, "#34d399", "2"), (20, "#fbbf24", "3"), (22, "#a78bfa", "4"), (22, "#a78bfa", "5"), (34, "#a78bfa", "6"), (32, "#a78bfa", "7"), (30, "#a78bfa", "8")):
        parts.append(f'<rect x="{x}" y="304" width="{w}" height="38" rx="6" fill="#13223e" stroke="{col}" stroke-width="2"/><text x="{x + w / 2}" y="328" fill="{col}" font-size="11" text-anchor="middle">{n}</text>')
        x += w + 2.4
    parts.append(_lines(61, 360, ["Incisor"], anchor="middle", size=9.8, colour="#34d399") + _lines(98, 374, ["Canine"], anchor="middle", size=9.8, colour="#fbbf24") + _lines(184, 360, ["Molar / premolar"], anchor="middle", size=9.8, colour="#a78bfa"))
    parts.append(_arrow(44, 394, 256, 394, colour="#fb7185") + _lines(150, 414, ["Variability is stronger distally", "Example: lateral incisor varies", "more than the central"], anchor="middle", size=10.6, step=18))
    parts.append(_panel(284, 266, 252, 216, "TWIN STUDIES"))
    for c, mono in ((350, True), (470, False)):
        if mono:
            parts.append(f'<circle cx="{c}" cy="310" r="13" fill="#8b5cf6"/><path d="M{c - 4} 323 L{c - 18} 346 M{c + 4} 323 L{c + 18} 346" stroke="#64748b" stroke-width="1.6"/><circle cx="{c - 20}" cy="358" r="12" fill="#8b5cf6"/><circle cx="{c + 20}" cy="358" r="12" fill="#8b5cf6"/>')
        else:
            parts.append(f'<circle cx="{c - 20}" cy="310" r="13" fill="#8b5cf6"/><circle cx="{c + 20}" cy="310" r="13" fill="#34d399"/><path d="M{c - 20} 323 L{c - 20} 346 M{c + 20} 323 L{c + 20} 346" stroke="#64748b" stroke-width="1.6"/><circle cx="{c - 20}" cy="358" r="12" fill="#8b5cf6"/><circle cx="{c + 20}" cy="358" r="12" fill="#34d399"/>')
        parts.append(_lines(c, 392, ["Monozygotic", "One ovum", "Identical genes"] if mono else ["Dizygotic", "Two ova, two sperms", "Like siblings"], anchor="middle", size=10.4, step=17))
    parts.append(_lines(410, 458, ["Compare genes with environment"], anchor="middle", size=10.4))
    parts.append(_card(544, 266, 252, 216, "OTHER METHODS AND RELAPSE", ["PEDIGREE: most common", "Trait along the family tree", "Bimaxillary protrusion, missing teeth,", "high arched palate", "", "INBREEDING: dominant or recessive", "", "RELAPSE: genetic expression may", "re-establish after treatment"], step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch41_system():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "COMPONENTS AND USES OF A COMPUTER (OAS p510-513)")]
    parts.append('<path d="M24 48 L204 48 L204 158 L796 158 L796 204 L204 204 L204 314 L24 314 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.8"/>')
    parts.append('<text x="114" y="70" fill="#ddd6fe" font-size="12.5" font-weight="700" text-anchor="middle">CPU: THE BRAIN</text><text x="500" y="186" fill="#ddd6fe" font-size="14" font-weight="700" text-anchor="middle">BUS SYSTEM</text>')
    for i, t in enumerate((["Arithmetic logic unit", "calculations and logic"], ["Registers", "store and keep track"], ["Control section", "regulates operations"])):
        parts.append(_flow_box(38, 84 + i * 74, 152, 58, t))
    for x, y, t, rows in ((218, 48, "INTERNAL MEMORY", ["RAM: Random Access Memory", "ROM: Read Only Memory"]), (512, 48, "EXTERNAL MEMORY", ["Hard disk, floppy disk", "CD-ROM, magnetic tape"]), (218, 226, "INPUT DEVICES", ["Keyboard (principal)", "Mouse, scanner, light pen"]), (512, 226, "OUTPUT DEVICES", ["Monitor (visual display unit)", "Printers"])):
        parts.append(_card(x, y, 284, 88, t, rows, step=18))
    parts.append(_arrow(360, 137, 360, 157) + _arrow(654, 146, 654, 157) + _arrow(654, 146, 654, 137) + _arrow(360, 225, 360, 205) + _arrow(654, 205, 654, 225))
    parts.append(_card(24, 328, 252, 176, "ADMINISTRATIVE", ["Appointments, recalls, missed visits", "Billing, accounting", "Correspondence, word processing", "Inventory, supply orders", "Insurance claims", "Referral information"], step=22))
    parts.append(_card(284, 328, 252, 176, "CLINICAL", ["Patient records, evaluation", "Patient motivation", "CAD, CAM appliance design", "Computerized imaging", "Cephalometrics, growth prediction", "Diagnosis and treatment planning"], step=22))
    parts.append(_card(544, 328, 252, 176, "OTHER", ["Survey data base", "Continuing education", "Review of literature", "Research", "Case presentations", "Entertainment"], step=22))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch41_ceph():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>',
             _title(820, "COMPUTERIZED CEPHALOMETRICS AND NMR (OAS p517-519)"), _panel(24, 48, 772, 176, "DIGI GRAPH: SONIC DIGITIZING, NO RADIOGRAPH")]
    parts.append('<g transform="translate(24,84)"><path d="M62 4 Q100 4 104 34 L118 58 Q120 64 108 66 Q116 72 112 78 Q116 84 110 88 Q114 104 96 108 L70 106 L66 124" fill="none" stroke="#e2e8f0" stroke-width="2"/><circle cx="106" cy="34" r="4" fill="#fb7185"/><circle cx="118" cy="60" r="4" fill="#fb7185"/><circle cx="111" cy="98" r="4" fill="#fb7185"/><path d="M124 57 L172 40" stroke="#7dd3fc" stroke-width="5" stroke-linecap="round"/></g>')
    parts.append('<path d="M206 114 Q216 124 206 136 M216 106 Q232 124 216 144 M226 98 Q248 124 226 152" fill="none" stroke="#34d399" stroke-width="2"/>')
    parts.append(_lines(150, 214, ["Probe touches the skin landmark"], anchor="middle", size=10))
    parts.append(_arrow(246, 126, 270, 126) + _flow_box(274, 100, 116, 52, ["Microphone", "records the sound"]) + _arrow(391, 126, 415, 126) + _flow_box(419, 100, 116, 52, ["X, Y and Z", "co-ordinates"]) + _arrow(536, 126, 560, 126) + _flow_box(564, 92, 210, 68, ["Monitor: 14 analyses, tracing,", "superimposition, visual", "treatment objectives"], fill="#2e1065", colour="#ddd6fe"))
    parts.append(_lines(524, 188, ["Norms adjusted for age, sex, race and head size. Work station 5' x 3' x 7'"], anchor="middle", size=10.4))
    parts.append(_panel(24, 236, 772, 92, "NMR: HOW THE IMAGE IS MADE"))
    steps = (["Large magnetic", "field"], ["Nuclei", "align"], ["Radio waves", "on"], ["Waves off:", "nuclei relax"], ["Signals", "re-emitted"], ["Computer", "image"])
    for i, t in enumerate(steps):
        x = 40 + i * 126
        parts.append(_flow_box(x, 270, 104, 44, t))
        if i < 5:
            parts.append(_arrow(x + 105, 292, x + 124, 292))
    parts.append(_card(24, 340, 252, 124, "JOE (RMO)", ["Lateral or frontal tracings", "Ricketts, Jarabak, Steiner,", "Sassouni, Grummons", "Visual normal; problem list"], step=20))
    parts.append(_card(284, 340, 252, 124, "PORDIOS (DENMARK)", ["Digitizer, video or scanner", "Norms changed for ethnic groups", "Eight languages", "Double digitization: less error"], step=20))
    parts.append(_card(544, 340, 252, 124, "WHY COMPUTERIZE?", ["10% of the manual time", "Easy storage and retrieval", "Joined to office management", "Combined with other records"], step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch42_scope():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "THE ADULT ORTHODONTIC PATIENT (OAS p521-526)")]
    parts.append(_flow_box(24, 48, 372, 44, ["ADULT: no growth, tooth movement only", "Need: symptoms, detected by the patient"], fill="#2e1065", colour="#ddd6fe"))
    parts.append(_flow_box(424, 48, 372, 44, ["CHILD: tooth movement plus growth", "Need: signs, detected by parents or practitioner"]))
    parts.append(_card(24, 106, 372, 156, "INDICATIONS (RAVINS)", ["1. Better tooth-periodontal tissue relationship", "2. Improved plane of occlusion", "3. Space balanced for prosthetic replacement", "4. Normal tooth-to-tooth contact", "5. Co-ordination with muscles and TMJ", "6. Aesthetic desires"], step=20, stroke="#34d399", colour="#6ee7b7"))
    parts.append(_card(424, 106, 372, 156, "CONTRAINDICATIONS (BARRER)", ["1. Severe skeletal discrepancies", "2. Advanced local or systemic disease", "3. Excessive alveolar bone loss", "4. Result not perceived as satisfactory", "5. Poor stability prognosis", "6. Lack of motivation"], step=20, stroke="#fb7185", colour="#fda4af"))
    parts.append(_card(24, 276, 252, 124, "THE ADULT TOOTH", ["More wear facets", "Shorter cusps", "Shallower fossae", "Fillings, crowns, bridges"], step=20))
    parts.append(_card(284, 276, 252, 124, "ROUTINE EXTRA FILMS", ["Periapical", "Occlusal", "TMJ", "(with panorogram, cephalogram)"], step=20))
    parts.append(_card(544, 276, 252, 124, "ADDITIONAL PROCEDURES", ["Full TMJ series of X-rays", "Muscle examination", "Stress evaluation", "Diet evaluation"], step=20))
    parts.append('<text x="410" y="424" fill="#c4b5fd" font-size="12" font-weight="700" text-anchor="middle">PERIODONTAL CARE</text>')
    for i, t in enumerate((["BEFORE", "Eliminate disease;", "consult the periodontist"], ["DURING", "Re-evaluation and", "constant therapy"], ["AFTER", "Periodontal care; long-term,", "often fixed, retention"])):
        parts.append(_flow_box(24 + i * 272, 436, 228, 64, t))
        if i < 2:
            parts.append(_arrow(254 + i * 272, 468, 293 + i * 272, 468))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch42_resistance():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>',
             _title(820, "BONE LOSS AND THE CENTRE OF RESISTANCE (OAS p524)"),
             _panel(24, 48, 378, 296, "NORMAL BONE SUPPORT"), _panel(418, 48, 378, 296, "REDUCED BONE SUPPORT")]
    for cx, crest, note in ((190, 172, ["Shorter distance:", "smaller tipping", "moment"]), (584, 230, ["Longer distance:", "greater tipping", "moment"])):
        cr = 310 - 0.6 * (310 - crest)
        parts.append(f'<path d="M{cx - 84} {crest} L{cx + 84} {crest} L{cx + 84} 330 L{cx - 84} 330 Z" fill="#334155"/>')
        parts.append(f'<path d="M{cx - 31} {crest} L{cx - 14} 306 Q{cx} 322 {cx + 14} 306 L{cx + 31} {crest} Z" fill="#0f766e"/>')
        parts.append(f'<path d="M{cx - 26} 150 L{cx - 10} 302 Q{cx} 314 {cx + 10} 302 L{cx + 26} 150 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
        parts.append(f'<path d="M{cx - 26} 150 Q{cx - 36} 112 {cx - 22} 88 Q{cx} 78 {cx + 22} 88 Q{cx + 36} 112 {cx + 26} 150 Q{cx} 160 {cx - 26} 150 Z" fill="#1e293b" stroke="#e2e8f0" stroke-width="1.6"/>')
        parts.append(_arrow(cx - 110, 118, cx - 33, 118, colour="#fb7185", width=3) + _lines(cx - 78, 106, ["Force"], colour="#fda4af", anchor="middle"))
        parts.append(f'<circle cx="{cx}" cy="{cr:.0f}" r="6" fill="#fbbf24"/>')
        parts.append(f'<path d="M{cx + 36} 118 L{cx + 108} 118 M{cx + 8} {cr:.0f} L{cx + 108} {cr:.0f}" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4,3"/>')
        parts.append(_arrow(cx + 100, (118 + cr) / 2, cx + 100, 120, colour="#34d399") + _arrow(cx + 100, (118 + cr) / 2, cx + 100, cr - 1, colour="#34d399"))
        parts.append(_lines(cx + 110, 146, note, colour="#6ee7b7", size=10))
        parts.append(_lines(cx + 112, cr + 4, ["Centre of", "resistance"], colour="#fde68a", size=10, step=13))
        parts.append(_lines(cx - 90, crest + 4, ["Crest"], size=10, anchor="end"))
    parts.append(_card(24, 356, 252, 148, "BONE LOSS LEADS TO", ["Smaller PDL area", "More pressure for the same force", "Centre of resistance moves apically", "Greater tipping moment"], step=22))
    parts.append(_card(284, 356, 252, 148, "SO IN ADULTS", ["Lower forces than in children", "Initial forces lower still", "Higher moment to force ratio", "Light continuous intrusive force", "with marginal bone loss"], step=22))
    parts.append(_card(544, 356, 252, 148, "PROFITT'S THREE AREAS", ["Comprehensive: over six months", "Adjunctive: limited goals", "(uprighting, forced eruption,", "alignment)", "Surgical: orthognathic surgery"], step=22))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch01_triad():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>',
             _title(820, "JACKSON'S TRIAD AND ORTHODONTIC SERVICES (OAS p20-22)"), _panel(24, 48, 440, 260, "AIMS OF TREATMENT: JACKSON'S TRIAD")]
    parts.append('<path d="M244 108 L122 262 L366 262 Z" fill="#2e1065" fill-opacity="0.55" stroke="#a78bfa" stroke-width="2.4"/>')
    parts.append(_lines(244, 200, ["Balance of dentition,", "skeleton and", "soft tissue"], anchor="middle", size=10.6))
    parts.append(_flow_box(164, 82, 160, 32, ["Functional efficiency"], fill="#4c1d95") + _flow_box(42, 258, 160, 32, ["Structural balance"], fill="#4c1d95") + _flow_box(286, 258, 160, 32, ["Esthetic harmony"], fill="#4c1d95"))
    parts.append(_card(476, 48, 320, 260, "UNFAVOURABLE SEQUELAE OF MALOCCLUSION", ["1. Poor facial appearance", "2. Risk of caries", "3. Predisposition to periodontal diseases", "4. Psychological disturbances", "5. Risk of trauma (proclined teeth)", "6. Abnormal deglutition, speech, respiration", "7. TMJ problems"], size=10.8, step=27))
    for i, (t, rows) in enumerate((("PREVENTIVE", ["Before the onset", "Preserve what is normal"]), ("INTERCEPTIVE", ["Early stage", "Eliminate or reduce severity"]), ("CORRECTIVE", ["Fully established", "malocclusion"]), ("SURGICAL", ["Etiologic factor or", "very severe deformity"]))):
        x = 24 + i * 197
        parts.append(_card(x, 330, 180, 84, t, rows, size=10.4, step=18))
        if i:
            parts.append(_arrow(x - 16, 372, x - 1, 372))
    parts.append(_lines(410, 444, ["Services offered by the orthodontist: increasing severity from left to right"], anchor="middle", size=10.8))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch01_history():
    ev = (("1000 B.C.", ["First attempts", "at treatment"]), ("25 B.C.-A.D. 50", ["Celsus:", "finger pressure"]), ("1723", ["Fauchard:", "Bandelette"]), ("1893", ["Baker: inter-", "maxillary elastics"]), ("1902", ["Robin:", "monobloc"]),
          ("1910", ["Anderson:", "activator"]), ("1931", ["Broadbent, Hofarath:", "cephalometrics"]), ("1955", ["Buonocore:", "acid etch"]), ("1969-1973", ["Frankel: function", "regulator"]), ("Early seventies", ["Andrews:", "straight wire"]))
    parts = [_SVG_OPEN.format(w=820, h=450), '<rect width="820" height="450" fill="#0b1329" rx="12"/>', _title(820, "TIME LINE OF ORTHODONTICS (OAS p22-24)")]
    for r in range(2):
        y = 110 + r * 120
        parts.append(_arrow(30, y, 796, y, colour="#64748b"))
        for k in range(5):
            d, t = ev[r * 5 + k]
            x = 98 + k * 152
            parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#8b5cf6" stroke="#e2e8f0" stroke-width="1.5"/>')
            parts.append(_lines(x, y - 18, [d], colour="#fbbf24", size=11.5, anchor="middle") + _lines(x, y + 26, t, size=10.8, step=16, anchor="middle"))
    parts.append(_card(24, 304, 380, 124, "EDWARD H. ANGLE (1855-1930)", ["Father of Modern Orthodontics", "Classification; pin and tube; edgewise", "Retain all teeth: arch expansion", "Supported on non-extraction by Dewey"], size=10.8, step=20))
    parts.append(_card(416, 304, 380, 124, "CALVIN CASE (1847-1923)", ["Critic of Angle", "Facial improvement as the guide", "Remove certain teeth for stability", "Begg also advocated some extractions"], size=10.8, step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch02_scammon():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>',
             _title(820, "SCAMMON'S GROWTH CURVE AND CEPHALO-CAUDAL GRADIENT (OAS p28-29)"), _panel(24, 48, 440, 412, "PERCENTAGE OF ADULT SIZE AGAINST AGE")]
    parts.append('<path d="M84 90 L84 400 L444 400" fill="none" stroke="#94a3b8" stroke-width="1.8"/><path d="M84 250 L440 250" stroke="#475569" stroke-dasharray="4,4"/>')
    parts.append(_lines(76, 104, ["200%"], anchor="end", size=10.4) + _lines(76, 254, ["100%"], anchor="end", size=10.4) + _lines(76, 404, ["0"], anchor="end", size=10.4))
    parts.append(_lines(90, 420, ["Birth"], size=10.4) + _lines(260, 420, ["10 years"], anchor="middle", size=10.4) + _lines(424, 420, ["20 years"], anchor="middle", size=10.4))
    for d, c in (("M84 400 C130 330 170 260 200 170 C222 100 262 92 290 150 C320 215 370 245 424 250", "#34d399"),
                 ("M84 400 C104 300 134 254 210 250 L424 250", "#7dd3fc"),
                 ("M84 400 C104 350 130 330 180 322 C250 316 290 310 320 290 C350 262 380 252 424 250", "#fbbf24"),
                 ("M84 400 C110 388 180 384 270 382 C320 378 350 320 370 290 C385 262 400 252 424 250", "#fb7185")):
        parts.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.6"/>')
    parts.append(_lines(150, 138, ["Lymphoid"], colour="#34d399", size=11.5) + _lines(108, 240, ["Neural"], colour="#7dd3fc", size=11.5) + _lines(190, 344, ["General (S shaped)"], colour="#fbbf24", size=11.5) + _lines(180, 374, ["Genital"], colour="#fb7185", size=11.5))
    parts.append(_lines(244, 444, ["Lymphoid nears 200%, then involutes by about 18 years"], anchor="middle", size=10.6))
    parts.append(_panel(476, 48, 320, 412, "HEAD AS A SHARE OF BODY LENGTH"))
    for x, pct, t in ((530, 0.50, ["3rd month", "intra-uterine", "50%"]), (636, 0.30, ["Birth", "", "30%"]), (742, 0.12, ["Adult", "", "12%"])):
        H, y0 = 220, 90
        h = H * pct
        parts.append(f'<ellipse cx="{x}" cy="{y0 + h / 2:.1f}" rx="{min(32, h * 0.4):.1f}" ry="{h / 2:.1f}" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.8"/>')
        leg = {0.50: 0.18, 0.30: 0.33, 0.12: 0.50}[pct] * H
        top, bot = y0 + h, y0 + H - leg
        parts.append(f'<rect x="{x - 16}" y="{top:.1f}" width="32" height="{bot - top:.1f}" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.5"/><path d="M{x - 9} {bot:.1f} L{x - 10} {y0 + H} M{x + 9} {bot:.1f} L{x + 10} {y0 + H}" stroke="#e2e8f0" stroke-width="5" stroke-linecap="round"/>')
        parts.append(_lines(x, 336, t, anchor="middle", size=10.8))
    parts.append(_arrow(560, 392, 712, 392) + _lines(636, 414, ["Growth increases from head towards the feet", "Adult lower limbs: almost 50% of body length"], anchor="middle", size=10.6))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch02_implants():
    parts = [_SVG_OPEN.format(w=820, h=490), '<rect width="820" height="490" fill="#0b1329" rx="12"/>', _title(820, "METHODS OF STUDYING GROWTH: BJORK'S IMPLANT SITES (OAS p30-32)"),
             _panel(24, 48, 252, 260, "MAXILLA, FRONT"), _panel(284, 48, 252, 260, "PALATE"), _panel(544, 48, 252, 260, "MANDIBLE, RIGHT SIDE")]
    dot = lambda x, y, n: f'<circle cx="{x}" cy="{y}" r="8" fill="#fbbf24"/><text x="{x}" y="{y + 4}" fill="#0b1329" font-size="10.5" font-weight="700" text-anchor="middle">{n}</text>'
    parts.append('<path d="M62 120 L112 108 Q128 88 150 88 Q172 88 188 108 L238 120 L226 160 L198 176 L196 214 L104 214 L102 176 L74 160 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/><path d="M150 112 L134 158 L166 158 Z" fill="#0b1329" stroke="#94a3b8"/>')
    parts.append("".join(f'<rect x="{106 + k * 11}" y="214" width="10" height="16" rx="3" fill="#13223e" stroke="#94a3b8"/>' for k in range(8)))
    parts.append(dot(150, 174, 2) + dot(88, 146, 3) + dot(212, 146, 3))
    parts.append(_lines(150, 258, ["2. Below the anterior nasal spine", "3. Either side of the zygomatic process"], anchor="middle", size=10.4))
    parts.append('<path d="M326 218 Q322 96 410 92 Q498 96 494 218 L470 218 Q474 120 410 118 Q346 120 350 218 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M350 218 Q346 120 410 118 Q474 120 470 218 Z" fill="#101a33" stroke="#64748b"/><path d="M410 122 L410 216" stroke="#64748b" stroke-dasharray="3,3"/>')
    parts.append(dot(432, 134, 1) + dot(464, 180, 4))
    parts.append(_lines(410, 246, ["1. Behind the deciduous canines", "4. Border of hard palate and alveolar", "process, medial to the first molar"], anchor="middle", size=10.4))
    parts.append('<path d="M586 92 Q598 82 606 96 L618 132 L634 104 L648 104 L652 160 L758 160 Q772 172 764 198 Q758 218 736 218 L620 218 Q600 212 596 180 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/>')
    parts.append("".join(f'<rect x="{654 + k * 13}" y="146" width="12" height="16" rx="3" fill="#13223e" stroke="#94a3b8"/>' for k in range(8)))
    parts.append(dot(752, 196, 1) + dot(718, 204, 2) + dot(690, 204, 2) + dot(618, 158, 3))
    parts.append(_lines(670, 246, ["1. Symphysis, midline, below root tips", "2. Two pins in the body, below premolars", "3. Ramus, at the occlusal level"], anchor="middle", size=10.4))
    parts.append(_card(24, 322, 252, 148, "IMPLANTS", ["Bjork, 1969", "Tantalum", "1.5 mm long", "0.5 mm in diameter"], size=10.8, step=22))
    parts.append(_card(284, 322, 252, 148, "VITAL DYES", ["Alizarin Red 5, Acid Alizarin Blue", "Trypon Blue, tetracycline", "Lead acetate", "Belchier: madder plant"], size=10.8, step=22))
    parts.append(_card(544, 322, 252, 148, "OTHER METHODS", ["Biometric tests", "Radioisotopes: Tc, Ca, K", "Cephalometry; hand-wrist X-ray", "Natural markers", "Comparative anatomy"], size=10.8, step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch02_bone():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>', _title(820, "CORTICAL DRIFT, DISPLACEMENT AND OSTEOGENESIS (OAS p32-34)"),
             _panel(24, 48, 252, 200, "CORTICAL DRIFT"), _panel(284, 48, 252, 200, "PRIMARY DISPLACEMENT"), _panel(544, 48, 252, 200, "SECONDARY DISPLACEMENT")]
    parts.append('<rect x="104" y="92" width="50" height="104" fill="none" stroke="#64748b" stroke-dasharray="4,3"/><rect x="128" y="92" width="50" height="104" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/>')
    for k in range(5):
        y = 106 + k * 20
        parts.append(_lines(188, y + 4, ["+"], colour="#34d399", size=15) + _lines(90, y + 4, ["-"], colour="#fb7185", size=16))
    parts.append(_arrow(204, 142, 258, 142) + _lines(150, 218, ["Resorption (-) on one side, deposition (+)", "on the other: moves to the depositing side"], anchor="middle", size=10.2, step=16))
    mx = '<path d="M{a} 120 L{b} 112 L{c} 132 L{d} 172 L{e} 178 L{a} 172 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/>'
    parts.append('<path d="M312 104 Q340 88 372 98 L366 176 L352 176 L348 128 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.6"/>' + mx.format(a=392, b=440, c=474, d=478, e=470))
    parts.append("".join(_lines(377, 126 + k * 17, ["+"], colour="#34d399", size=15) for k in range(4)) + _arrow(484, 156, 520, 182) + _lines(410, 212, ["Own growth at the tuberosity", "Forward and downward"], anchor="middle", size=10.4, step=16))
    parts.append('<path d="M566 104 Q600 86 640 98 L634 176 L620 176 L614 128 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.6"/>' + "".join(_lines(586 + k * 16, 108 + (k % 2) * 6, ["+"], colour="#34d399", size=15) for k in range(3)) + mx.format(a=646, b=694, c=728, d=732, e=724))
    parts.append(_arrow(738, 156, 776, 182) + _lines(670, 212, ["Growth of the cranial base pushes it", "Forward and downward"], anchor="middle", size=10.4, step=16))
    for y, t, st in ((262, "ENDOCHONDRAL", (["Mesenchyme", "condenses"], ["Hyaline", "cartilage"], ["Matrix calcifies:", "alkaline", "phosphatase"], ["Cells die:", "primary areolae"], ["Vessels invade:", "secondary", "areolae"], ["Osteoblasts,", "osteoid,", "bone lamella"])),
                     (390, "INTRA-MEMBRANOUS", (["Mesenchyme", "aggregates"], ["Collagen", "bundles"], ["Osteoblasts:", "basophilic", "cytoplasm"], ["Osteoid round", "the fibers"], ["Calcium salts:", "bone lamella"], ["Entrapped cells", "= osteocytes"]))):
        parts.append(_panel(24, y, 772, 114, t))
        for k, s in enumerate(st):
            x = 38 + k * 126
            parts.append(_flow_box(x, y + 38, 110, 60, s, size=10.4))
            if k:
                parts.append(_arrow(x - 16, y + 68, x - 1, y + 68))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch02_theories():
    parts = [_SVG_OPEN.format(w=820, h=560), '<rect width="820" height="560" fill="#0b1329" rx="12"/>', _title(820, "THEORIES OF GROWTH: MOSS, ENLOW AND VAN LIMBORGH (OAS p34-38)"),
             _panel(24, 48, 516, 300, "FUNCTIONAL MATRIX CONCEPT (MELVIN MOSS)"), _panel(552, 48, 244, 300, "ENLOW'S EXPANDING V")]
    parts.append('<path d="M282 114 L282 128 L152 128 L152 142 M282 128 L412 128 L412 142 M152 174 L152 188 L94 188 L94 202 M152 188 L214 188 L214 202 M412 174 L412 188 L348 188 L348 202 M412 188 L472 188 L472 202" fill="none" stroke="#a78bfa" stroke-width="1.5"/>')
    parts.append(_flow_box(172, 80, 220, 34, ["Functional cranial component"], fill="#4c1d95", size=11.5) + _flow_box(82, 142, 140, 32, ["Skeletal unit"], size=11.2) + _flow_box(342, 142, 140, 32, ["Functional matrix"], size=11.2))
    parts.append(_flow_box(38, 202, 112, 72, ["MICRO", "Alveolar, condylar,", "angular, coronoid..."], size=10) + _flow_box(158, 202, 112, 72, ["MACRO", "Endocranial surface", "of the calvarium"], size=10))
    parts.append(_flow_box(292, 202, 112, 72, ["PERIOSTEAL", "Direct, active", "Muscles, vessels"], size=10, stroke="#34d399") + _flow_box(414, 202, 114, 72, ["CAPSULAR", "Indirect, passive", "Two capsules"], size=10, stroke="#fbbf24"))
    parts.append(_lines(348, 296, ["TRANSFORMATION", "Size and shape", "Deposition, resorption"], anchor="middle", size=10.2, step=16, colour="#34d399") + _lines(472, 296, ["TRANSLATION", "Position in space", "Capsule expands"], anchor="middle", size=10.2, step=16, colour="#fbbf24"))
    parts.append(_lines(152, 300, ["Bone is secondary: it responds", "to non-skeletal tissues"], anchor="middle", size=10.4))
    parts.append('<path d="M594 104 L674 280 L754 104 L728 104 L674 232 L620 104 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/>')
    for k in range(4):
        parts.append(_lines(634 + k * 9, 128 + k * 22, ["+"], colour="#34d399", size=15) + _lines(706 - k * 9, 128 + k * 22, ["+"], colour="#34d399", size=15))
        parts.append(_lines(592 + k * 13, 150 + k * 28, ["-"], colour="#fb7185", size=16) + _lines(750 - k * 13, 150 + k * 28, ["-"], colour="#fb7185", size=16))
    parts.append(_arrow(607, 100, 600, 78) + _arrow(741, 100, 748, 78) + _lines(674, 306, ["Inner side deposits (+), outer resorbs (-)", "Moves towards the wide ends"], anchor="middle", size=10.2, step=17))
    parts.append(_card(24, 360, 250, 182, "SICHER AND SCOTT", ["SICHER: sutures are primary", "Against: transplanted suture stops;", "growth in cleft palate; hydrocephaly", "", "SCOTT: cartilage is primary", "Nasal septum is the pacemaker", "Condyles as epiphyseal plates"], size=10.3, step=19))
    parts.append(_card(284, 360, 250, 182, "VAN LIMBORGH, 1970", ["1. Intrinsic genetic", "2. Local epigenetic (brain, eyes)", "3. General epigenetic (hormones)", "4. Local environmental (habits)", "5. General environmental (nutrition)"], size=10.5, step=25))
    parts.append(_card(544, 360, 252, 182, "ENLOW'S COUNTERPARTS", ["Nasomaxilla: anterior cranial fossa", "Pharyngeal space: middle fossa", "Middle fossa: breadth of ramus", "Maxillary arch: mandibular arch", "Bony maxilla: corpus of mandible", "Tuberosity: lingual tuberosity"], size=10.4, step=22))
    parts.append('</svg>')
    return "".join(parts)


def _pm(points, sign, size=15):
    """Deposition (+, green) or resorption (-, red) marks at a list of points."""
    return "".join(_lines(x, y, [sign], colour="#34d399" if sign == "+" else "#fb7185", size=size, anchor="middle") for x, y in points)


def _svg_ch03_base():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>', _title(820, "CRANIAL BASE: CARTILAGES, FLEXURE AND SYNCHONDROSIS (OAS p40-49)"),
             _panel(24, 48, 300, 300, "CARTILAGES, FROM ABOVE"), _panel(334, 48, 200, 300, "FLEXURE"), _panel(544, 48, 252, 300, "SPHENO-OCCIPITAL SYNCHONDROSIS")]
    parts.append('<ellipse cx="174" cy="196" rx="100" ry="118" fill="#0b1329" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5,4"/>')
    parts.append('<g fill="#4c1d95" stroke="#a78bfa" stroke-width="1.5"><rect x="158" y="90" width="13" height="28" rx="5"/><rect x="177" y="90" width="13" height="28" rx="5"/><rect x="158" y="124" width="13" height="18" rx="4"/><rect x="177" y="124" width="13" height="18" rx="4"/><ellipse cx="136" cy="134" rx="14" ry="6"/><ellipse cx="212" cy="134" rx="14" ry="6"/><ellipse cx="124" cy="164" rx="15" ry="8"/><ellipse cx="224" cy="164" rx="15" ry="8"/><rect x="152" y="152" width="16" height="16" rx="3"/><rect x="180" y="152" width="16" height="16" rx="3"/><path d="M156 178 L192 178 L190 224 L158 224 Z"/><ellipse cx="116" cy="222" rx="22" ry="15"/><ellipse cx="232" cy="222" rx="22" ry="15"/></g><circle cx="174" cy="252" r="20" fill="#0b1329" stroke="#e2e8f0" stroke-width="1.5"/>')
    for x, y, n in ((164, 108, 1), (164, 137, 2), (136, 138, 3), (174, 206, 4), (116, 226, 5), (124, 168, 6), (160, 164, 7)):
        parts.append(f'<text x="{x}" y="{y}" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">{n}</text>')
    parts.append(_lines(174, 330, ["1 Nasal  2 Presphenoid  3 Orbito-sphenoid"], anchor="middle", size=10) + _lines(174, 342, ["4 Parachordal  5 Otic  6 Ali-sphenoid  7 Post-sphenoid"], anchor="middle", size=9.4))
    parts.append('<path d="M374 150 Q370 94 430 90 Q492 92 492 150 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/><ellipse cx="490" cy="140" rx="5" ry="10" fill="#fbbf24"/>' + _arrow(496, 140, 524, 140))
    parts.append('<path d="M374 262 Q370 202 430 198 Q496 202 492 262 Q488 284 468 290 L446 262 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/><ellipse cx="478" cy="286" rx="11" ry="5" fill="#fbbf24"/>' + _arrow(478, 292, 478, 316))
    parts.append(_lines(420, 172, ["Early: directed backwards"], anchor="middle", size=10.2) + _lines(400, 304, ["Flexed: downwards", "65 degrees, 10th week"], anchor="middle", size=10.2, step=15))
    parts.append('<rect x="562" y="118" width="78" height="62" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><rect x="700" y="118" width="78" height="62" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><rect x="640" y="118" width="24" height="62" fill="#4c1d95"/><rect x="664" y="118" width="12" height="62" fill="#fbbf24"/><rect x="676" y="118" width="24" height="62" fill="#4c1d95"/>')
    parts.append(_lines(601, 152, ["Sphenoid"], anchor="middle", size=11) + _lines(739, 152, ["Occipital"], anchor="middle", size=11) + _arrow(626, 100, 576, 100) + _arrow(714, 100, 764, 100))
    parts.append(_lines(670, 206, ["Two epiphyseal plates back to back", "Yellow: common reserve cartilage", "Pressure adapted growth", "Active up to 12-15 years", "Closure on average 13-15 years", "Fused by 20 years"], anchor="middle", size=10.8, step=22))
    parts.append(_card(24, 362, 250, 140, "OTHER SYNCHONDROSES", ["Inter-sphenoid: at birth", "Intra-occipital: 3-5 years", "Spheno-ethmoid: 5-25 years"], size=11, step=26))
    parts.append(_card(284, 362, 250, 140, "SHARE OF ADULT SIZE", ["Birth: 55-60%", "4-7 years: 94%", "8-13 years: 98%"], size=11, step=26))
    parts.append(_card(544, 362, 252, 140, "POST-NATAL REMODELING", ["Ridges: deposition", "Floor: resorption", "Foramina drift with the brain"], size=11, step=26))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch03_palate():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>', _title(820, "DEVELOPMENT OF THE FACE AND PALATE (OAS p42-45)"),
             _panel(24, 48, 300, 290, "FACIAL PROCESSES"), _panel(334, 48, 226, 290, "BEFORE: SHELVES VERTICAL"), _panel(570, 48, 226, 290, "7TH WEEK: HORIZONTAL")]
    parts.append('<path d="M104 176 Q96 84 174 82 Q252 84 244 176 Q212 150 174 158 Q136 150 104 176 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/>')
    parts.append("".join(f'<circle cx="{x}" cy="168" r="17" fill="#13223e" stroke="#fbbf24" stroke-width="5"/><circle cx="{x}" cy="168" r="6" fill="#0b1329"/>' for x in (146, 202)))
    parts.append('<path d="M96 182 Q88 224 132 224 Q150 212 138 196 Q118 192 96 182 Z M252 182 Q260 224 216 224 Q198 212 210 196 Q230 192 252 182 Z" fill="#13223e" stroke="#34d399" stroke-width="2"/><path d="M100 232 Q110 280 174 282 Q238 280 248 232 Q212 244 174 244 Q136 244 100 232 Z" fill="#13223e" stroke="#7dd3fc" stroke-width="2"/><ellipse cx="174" cy="222" rx="28" ry="14" fill="#020617" stroke="#e2e8f0"/><path d="M174 268 L174 281" stroke="#7dd3fc" stroke-dasharray="3,3"/>')
    parts.append(_lines(174, 118, ["Fronto-nasal"], anchor="middle", size=11) + _lines(174, 226, ["Stomodeum"], anchor="middle", size=9) + _lines(62, 212, ["Maxillary"], anchor="middle", size=10.4, colour="#34d399") + _lines(174, 262, ["Mandibular"], anchor="middle", size=10.4, colour="#7dd3fc") + _lines(174, 306, ["Yellow rings: medial and lateral nasal", "processes around the nasal pits"], anchor="middle", size=10.2, step=15, colour="#fbbf24"))
    head = '<path d="M{a} 100 Q{b} 84 {c} 100 L{c} 236 Q{b} 268 {a} 236 Z" fill="#0f1b36" stroke="#e2e8f0" stroke-width="1.7"/><path d="M{b} 92 L{b} {n}" stroke="#fbbf24" stroke-width="5" stroke-linecap="round"/>'
    parts.append(head.format(a=374, b=447, c=520, n=164) + '<path d="M374 140 L404 146 L410 226 L396 228 L388 172 L374 170 Z M520 140 L490 146 L484 226 L498 228 L506 172 L520 170 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/><path d="M420 240 Q414 176 447 172 Q480 176 474 240 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.6"/>')
    parts.append(head.format(a=610, b=683, c=756, n=156) + '<path d="M610 144 L678 154 L678 168 L610 172 Z M756 144 L688 154 L688 168 L756 172 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/><path d="M640 242 Q636 206 683 202 Q730 206 726 242 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.6"/>')
    parts.append(_lines(447, 212, ["Tongue"], anchor="middle", size=10.4) + _lines(683, 228, ["Tongue"], anchor="middle", size=10.4) + _lines(447, 288, ["Tongue between the shelves", "Yellow: nasal septum"], anchor="middle", size=10.6) + _lines(683, 288, ["Tongue withdrawn", "Close together by 8 1/2 weeks"], anchor="middle", size=10.6))
    parts.append(_card(24, 352, 250, 100, "CONTRIBUTIONS TO THE PALATE", ["Fronto-nasal: premaxillary region", "Palatal shelves: rest of the palate"], size=10.8, step=24) + _card(284, 352, 250, 100, "FUSION", ["Starts behind the premaxilla", "Closes anteriorly and posteriorly"], size=10.8, step=24) + _card(544, 352, 252, 100, "OSSIFICATION", ["8th week, intramembranous", "Mid-palatal suture: 12-14 years"], size=10.8, step=24))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch03_meckel():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>', _title(820, "PRENATAL MANDIBLE: MECKEL'S AND CONDYLAR CARTILAGES (OAS p45-47)"),
             _panel(24, 48, 470, 270, "MECKEL'S CARTILAGE, SIDE VIEW"), _panel(506, 48, 290, 270, "CONDYLAR CARTILAGE")]
    parts.append('<path d="M96 118 Q180 150 260 210 Q340 258 440 262" fill="none" stroke="#a78bfa" stroke-width="16" stroke-linecap="round"/><path d="M108 94 Q200 126 282 186 Q300 200 314 206 Q380 230 440 236 M314 206 L340 184" fill="none" stroke="#fbbf24" stroke-width="3"/><path d="M262 246 Q320 292 408 288 Q384 262 330 246 Q296 230 276 214 Z" fill="#94a3b8" fill-opacity="0.45" stroke="#e2e8f0" stroke-width="1.5"/><circle cx="314" cy="240" r="8" fill="#34d399"/><circle cx="92" cy="114" r="17" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
    parts.append(_lines(68, 156, ["Otic capsule end:", "malleus and incus"], size=10.4, step=14) + _lines(196, 108, ["Inferior alveolar nerve"], size=10.6, colour="#fbbf24") + _lines(346, 180, ["Mental branch"], size=10.4, colour="#fbbf24") + _lines(410, 222, ["Incisive branch"], anchor="middle", size=10.4, colour="#fbbf24"))
    parts.append(_lines(440, 290, ["Symphysis"], anchor="middle", size=10.4) + _lines(66, 236, ["Green: ossification centre,", "6th week, one for each half", "Grey: membrane bone lateral", "to the cartilage"], size=10.4, step=16))
    stages = ((566, "5th week", '<circle cx="0" cy="-34" r="8" fill="#a78bfa"/><path d="M-26 20 Q-20 -6 10 -14 Q26 -6 14 14 Q-6 34 -26 20 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'),
              (650, "10th-14th week", '<path d="M8 -36 Q26 -38 24 -18 L16 6 Q8 0 6 -14 Z" fill="#a78bfa"/><path d="M-30 24 Q-24 0 -10 -10 L4 -18 L24 4 Q22 26 0 36 Q-22 40 -30 24 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'),
              (738, "By 4 months", '<path d="M-34 28 L-18 4 L-20 -26 L-8 -34 L4 -22 L18 -34 L28 -14 L26 14 L6 36 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M12 -32 Q26 -42 32 -22 L26 -14 Z" fill="#a78bfa"/>'))
    for x, t, g in stages:
        parts.append(f'<g transform="translate({x},150)">{g}</g>' + _lines(x, 212, [t], anchor="middle", size=10.4))
    parts.append(_lines(651, 246, ["Separate at first, then fuses with the ramus", "Upper end persists: growth and", "articular cartilage"], anchor="middle", size=10.6, step=18))
    parts.append(_card(24, 332, 250, 130, "REMNANTS OF MECKEL'S", ["Mental ossicles; incus, malleus", "Spine of sphenoid", "Anterior ligament of malleus", "Spheno-mandibular ligament"], size=10.6, step=21))
    parts.append(_card(284, 332, 250, 130, "INTRAMEMBRANOUS", ["Body and ramus", "Stops at the future lingula", "Trough formed for tooth buds"], size=10.8, step=24))
    parts.append(_card(544, 332, 252, 130, "ENDOCHONDRAL: 3 AREAS", ["Condylar process", "Coronoid process: gone before birth", "Mental region: 7th month"], size=10.8, step=24))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch03_maxilla():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>', _title(820, "POST-NATAL GROWTH OF THE MAXILLA (OAS p49-51)"),
             _panel(24, 48, 380, 290, "SUTURES AND DISPLACEMENT"), _panel(416, 48, 380, 290, "SURFACE REMODELING, FRONT VIEW")]
    parts.append('<path d="M50 120 Q110 76 196 92 L190 122 Q160 128 150 150 L144 216 L128 216 L124 160 Z" fill="#2e1065" stroke="#a78bfa" stroke-width="1.6"/><path d="M170 138 L214 112 L262 118 L292 150 L286 176 L304 196 L298 226 L166 226 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>')
    parts.append("".join(f'<rect x="{174 + k * 15}" y="226" width="14" height="16" rx="4" fill="#13223e" stroke="#94a3b8"/>' for k in range(8)))
    parts.append("".join(f'<path d="M{a} {b} L{a + 20} {b + 24}" stroke="#fbbf24" stroke-width="3"/>' for a, b in ((204, 96), (238, 98), (152, 128), (156, 164), (150, 200))))
    parts.append(_pm(((158, 186), (160, 202), (160, 220)), "+") + _arrow(312, 214, 356, 256))
    parts.append(_lines(330, 130, ["Yellow: five oblique,", "parallel sutures"], anchor="middle", size=10.4, step=15, colour="#fbbf24") + _lines(344, 278, ["Downward, forward"], anchor="middle", size=10.4, colour="#34d399") + _lines(150, 268, ["+ Tuberosity: primary displacement"], anchor="middle", size=10.4) + _lines(214, 304, ["Cranial base growth: secondary displacement,", "important in the primary dentition years"], anchor="middle", size=10.4, step=16))
    parts.append('<circle cx="520" cy="128" r="32" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/><circle cx="692" cy="128" r="32" fill="#13223e" stroke="#e2e8f0" stroke-width="1.7"/><path d="M574 116 Q606 96 638 116 L650 208 L562 208 Z" fill="#0b1329" stroke="#e2e8f0" stroke-width="1.7"/><path d="M606 108 L606 206" stroke="#64748b" stroke-width="2"/><path d="M500 180 L544 172 L548 216 L506 220 Z M712 180 L668 172 L664 216 L706 220 Z" fill="#0b1329" stroke="#94a3b8" stroke-width="1.5"/><path d="M536 262 L556 222 L656 222 L676 262" fill="none" stroke="#e2e8f0" stroke-width="2"/>')
    parts.append(_pm(((520, 156), (506, 153), (534, 153), (692, 156), (678, 153), (706, 153)), "+") + _pm(((580, 150), (576, 180), (632, 150), (637, 180), (586, 204), (624, 204), (512, 196), (536, 192), (700, 196), (676, 192)), "-") + _pm(((580, 240), (606, 240), (632, 240)), "+"))
    parts.append(_lines(606, 288, ["Nasal floor and walls resorb; palatal side deposits", "Orbital floor deposits; sinus walls resorb"], anchor="middle", size=10.6) + _arrow(606, 246, 606, 270))
    parts.append(_card(24, 352, 250, 110, "SUTURES", ["Fronto-nasal, fronto-maxillary", "Zygomatico-temporal and -maxillary", "Pterygo-palatine"], size=10.8, step=21) + _card(284, 352, 250, 110, "ZYGOMA", ["Bone moves posteriorly", "Arch: lateral deposition,", "medial resorption: wider face"], size=10.8, step=21) + _card(544, 352, 252, 110, "KEY", ["+ deposition, - resorption", "Alveolar deposition: height, palatal depth", "Sinus: mesial wall does not resorb"], size=10.6, step=21))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch03_mandible():
    man = '<path d="M60 40 Q72 26 86 40 L92 62 L108 78 L126 46 L142 48 L146 108 L268 108 Q288 122 280 146 Q286 168 262 178 L98 178 Q64 172 62 138 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.9"/>'
    parts = [_SVG_OPEN.format(w=820, h=490), '<rect width="820" height="490" fill="#0b1329" rx="12"/>', _title(820, "POST-NATAL GROWTH OF THE MANDIBLE (OAS p51-54)"),
             _panel(24, 48, 400, 290, "REMODELING: + DEPOSITION, - RESORPTION"), _panel(436, 48, 360, 290, "ROLE OF THE CONDYLE")]
    parts.append(f'<g transform="translate(56,64) scale(1.05)">{man}</g>')
    parts.append("".join(f'<rect x="{214 + k * 16}" y="162" width="15" height="16" rx="4" fill="#13223e" stroke="#94a3b8"/>' for k in range(8)))
    parts.append(_pm(((108, 124), (108, 150), (108, 176), (110, 204), (120, 232), (134, 96), (170, 264), (210, 264), (250, 264), (290, 264), (362, 240)), "+") + _pm(((222, 128), (222, 144), (220, 160), (358, 194), (362, 206)), "-"))
    parts.append(_arrow(96, 160, 56, 160) + _lines(62, 146, ["Ramus"], anchor="middle", size=10.2) + _lines(262, 138, ["Space for molars"], size=10.4, colour="#fb7185") + _lines(384, 214, ["Point B"], anchor="middle", size=10) + _lines(224, 296, ["Former ramal bone becomes the back of the body", "Coronoid: lingual deposition, V principle"], anchor="middle", size=10.6))
    parts.append(f'<g transform="translate(470,92) scale(0.46)">{man}</g><g transform="translate(470,210) scale(0.46)">{man}</g>')
    parts.append('<path d="M480 92 Q500 82 524 92" fill="none" stroke="#a78bfa" stroke-width="4"/><path d="M480 206 Q500 196 524 206" fill="none" stroke="#a78bfa" stroke-width="4"/>' + _arrow(503, 112, 503, 95, colour="#fbbf24") + _arrow(604, 160, 632, 180) + _arrow(604, 278, 632, 298))
    parts.append(_lines(716, 112, ["EARLIER VIEW", "Condylar cartilage", "pushes against the", "cranial base"], anchor="middle", size=10.6) + _lines(716, 230, ["PRESENT VIEW", "Soft tissues carry the", "mandible away; condyle", "fills in secondarily"], anchor="middle", size=10.6))
    parts.append(_pm(((497, 226), (510, 224)), "+", 13) + _lines(616, 324, ["Peak 12 1/2 - 14 years; ceases around 20"], anchor="middle", size=10.6, colour="#fbbf24"))
    parts.append(_card(24, 352, 250, 118, "LINGUAL TUBEROSITY", ["Equivalent of maxillary tuberosity", "Boundary of ramus and body", "Lingual fossa lies below it"], size=10.8, step=23) + _card(284, 352, 250, 118, "ALVEOLAR PROCESS", ["Develops with tooth buds", "Ledge for the 3rd molars", "Resorbs after extraction"], size=10.8, step=23) + _card(544, 352, 252, 118, "CHIN AND ANGLE", ["Chin: specific human characteristic", "More prominent in males", "Angle flares with age"], size=10.8, step=23))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch04_gumpads():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>', _title(820, "TOOTH DEVELOPMENT AND GUM PADS (OAS p55-59)"),
             _panel(24, 48, 480, 230, "ENAMEL ORGAN: BUD, CAP, BELL"), _panel(516, 48, 280, 300, "UPPER GUM PAD")]
    for x in (104, 254, 412):
        parts.append(f'<path d="M{x - 58} 88 L{x + 58} 88" stroke="#e2e8f0" stroke-width="4"/>')
    parts.append('<path d="M98 90 L98 116 Q80 128 88 150 Q104 168 120 150 Q128 128 110 116 L110 90 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/><path d="M82 172 Q104 160 126 172 Q120 190 104 190 Q88 190 82 172 Z" fill="#7f1d1d" stroke="#fb7185"/>')
    parts.append('<path d="M248 90 L248 112 Q206 118 208 170 Q218 176 226 166 Q234 146 254 146 Q274 146 282 166 Q290 176 300 170 Q302 118 260 112 L260 90 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/><path d="M230 172 Q236 152 254 152 Q272 152 278 172 Q268 186 254 186 Q240 186 230 172 Z" fill="#7f1d1d" stroke="#fb7185"/>')
    parts.append('<path d="M406 90 L406 108 Q352 114 350 196 L366 196 Q368 140 412 138 Q456 140 458 196 L474 196 Q472 114 418 108 L418 90 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/><path d="M370 196 Q372 144 412 142 Q452 144 454 196 Z" fill="#7f1d1d" stroke="#fb7185"/><path d="M340 200 Q336 104 402 100 M422 100 Q488 104 484 200" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="5,3"/>')
    parts.append(_lines(104, 216, ["BUD", "Low columnar rim,", "polygonal centre"], anchor="middle", size=10.4, step=16) + _lines(254, 216, ["CAP", "Outer, inner epithelium", "Stellate reticulum"], anchor="middle", size=10.4, step=16) + _lines(412, 216, ["BELL", "Ameloblasts, odontoblasts", "Stratum intermedium"], anchor="middle", size=10.4, step=16))
    parts.append('<path d="M560 262 Q548 92 656 88 Q764 92 752 262 L706 262 Q712 150 656 146 Q600 150 606 262 Z" fill="#7f1d1d" fill-opacity="0.6" stroke="#fb7185" stroke-width="1.8"/><path d="M584 262 Q574 122 656 118 Q738 122 728 262" fill="none" stroke="#e2e8f0" stroke-width="1.6" stroke-dasharray="4,3"/><path d="M656 88 L656 146" stroke="#94a3b8" stroke-width="1.5"/>')
    parts.append('<path d="M612 98 L634 150 M700 98 L678 150 M582 126 L618 164 M730 126 L694 164 M558 200 L606 208 M754 200 L706 208" stroke="#94a3b8" stroke-width="1.5"/><path d="M566 162 L611 182 M746 162 L701 182" stroke="#fbbf24" stroke-width="3.4"/>')
    parts.append(_lines(656, 206, ["Palate"], anchor="middle", size=10.6) + _lines(656, 286, ["Yellow: lateral sulcus, canine to first molar", "Dashed: dental groove", "Inner edge: gingival groove", "Five segments on each side = ten"], anchor="middle", size=10.4, step=16))
    parts.append(_card(24, 290, 236, 172, "WHAT EACH PART FORMS", ["Enamel organ: enamel", "Dental papilla: dentin and pulp", "Dental sac: cementum and", "periodontal ligament", "Root sheath: shape of the root"], size=10.8, step=23) + _card(268, 290, 236, 172, "DENTAL LAMINA, 6TH WEEK", ["Direct: deciduous teeth", "Distal growth: permanent molars", "Lingual extension: successors", "", "Red: dental papilla"], size=10.8, step=23))
    parts.append(_card(516, 360, 280, 102, "RELATION AT BIRTH", ["Upper pad overlaps all around", "Contact only in the first molar region", "Infantile open bite helps suckling"], size=10.6, step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch04_deciduous():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>', _title(820, "DECIDUOUS DENTITION: PRIMATE SPACES AND ERUPTION (OAS p59-63)"), _panel(24, 48, 772, 190, "DECIDUOUS TEETH IN OCCLUSION, SIDE VIEW (FRONT TO THE RIGHT)")]
    up = ((250, 66, "E"), (320, 56, "D"), (380, 40, "C"), (442, 32, "B"), (478, 40, "A"))
    lo = ((250, 68, "E"), (322, 52, "D"), (398, 36, "C"), (438, 30, "B"), (472, 30, "A"))
    for teeth, y, s in ((up, 92, 1), (lo, 150, -1)):
        for x, w, n in teeth:
            if s == 1:
                d = f"M{x} {y} Q{x + w / 2} {y - 8} {x + w} {y} L{x + w - 3} {y + 42} Q{x + w / 2} {y + 54} {x + 3} {y + 42} Z"
            else:
                d = f"M{x + 3} {y + 8} Q{x + w / 2} {y - 4} {x + w - 3} {y + 8} L{x + w} {y + 50} Q{x + w / 2} {y + 58} {x} {y + 50} Z"
            parts.append(f'<path d="{d}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><text x="{x + w / 2}" y="{y + (26 if s == 1 else 36)}" fill="#cbd5e1" font-size="12" text-anchor="middle">{n}</text>')
    parts.append(_arrow(431, 78, 431, 104, colour="#fbbf24") + _arrow(386, 222, 386, 196, colour="#fbbf24"))
    parts.append(_lines(590, 104, ["Upper primate space:", "MESIAL to the canine"], anchor="middle", size=11, colour="#fbbf24") + _lines(140, 180, ["Lower primate space:", "DISTAL to the canine"], anchor="middle", size=11, colour="#fbbf24") + '<path d="M250 84 L250 214" stroke="#34d399" stroke-width="2" stroke-dasharray="5,3"/>' + _lines(140, 104, ["Flush terminal plane"], anchor="middle", size=11, colour="#34d399"))
    parts.append(_panel(24, 250, 772, 120, "AVERAGE ERUPTION IN MONTHS") + _arrow(70, 316, 780, 316, colour="#64748b"))
    X = lambda m: 70 + (m - 5) * 35
    for m, t in ((7.5, "A"), (9, "B"), (14, "D"), (18, "C"), (24, "E")):
        parts.append(f'<circle cx="{X(m)}" cy="316" r="5" fill="#8b5cf6"/>' + _lines(X(m), 300, [f"{t} {m:g}"], anchor="middle", size=11))
    for m, t in ((6, "A"), (7, "B"), (12, "D"), (16, "C"), (20, "E")):
        parts.append(f'<circle cx="{X(m)}" cy="316" r="5" fill="#34d399"/>' + _lines(X(m), 338, [f"{t} {m:g}"], anchor="middle", size=11, colour="#34d399"))
    parts.append(_lines(410, 360, ["Above the line: maxillary. Below: mandibular (green). Sequence A - B - D - C - E"], anchor="middle", size=10.6))
    parts.append(_card(24, 382, 380, 72, "PERMANENT SEQUENCE, UPPER", ["6-1-2-4-3-5-7 or 6-1-2-3-4-5-7"], size=11.5) + _card(416, 382, 380, 72, "PERMANENT SEQUENCE, LOWER", ["6-1-2-3-4-5-7 or 6-1-2-4-3-5-7"], size=11.5))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch04_mixed():
    parts = [_SVG_OPEN.format(w=820, h=510), '<rect width="820" height="510" fill="#0b1329" rx="12"/>', _title(820, "MIXED DENTITION: TERMINAL PLANES, LEEWAY SPACE, UGLY DUCKLING (OAS p60-66)")]
    for i, (t, dx, cap) in enumerate((("FLUSH TERMINAL PLANE", 0, ["End on, then Class I", "after a 3-5 mm shift"]), ("MESIAL STEP", 18, ["Class I; Class III if the", "mandible keeps growing forward"]), ("DISTAL STEP", -18, ["Permanent molars may", "be in Class II"]))):
        x = 24 + i * 260
        parts.append(_panel(x, 48, 252, 196, t))
        bx = x + 98
        for y, off, up in ((86, 0, True), (134, dx, False)):
            for k, (w, n) in enumerate(((52, "E"), (42, "D"))):
                tx = bx + off + k * 54
                d = f"M{tx} {y} L{tx + w} {y} L{tx + w - 3} {y + 36} Q{tx + w / 2} {y + 46} {tx + 3} {y + 36} Z" if up else f"M{tx + 3} {y + 8} Q{tx + w / 2} {y - 2} {tx + w - 3} {y + 8} L{tx + w} {y + 44} L{tx} {y + 44} Z"
                parts.append(f'<path d="{d}" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><text x="{tx + w / 2}" y="{y + 26}" fill="#cbd5e1" font-size="12" text-anchor="middle">{n}</text>')
        parts.append(f'<path d="M{bx} 78 L{bx} 130" stroke="#fbbf24" stroke-width="2.6"/><path d="M{bx + dx} 132 L{bx + dx} 184" stroke="#34d399" stroke-width="2.6"/>' + _lines(x + 48, 108, ["Upper"], anchor="middle", size=10, colour="#fbbf24") + _lines(x + 48, 164, ["Lower"], anchor="middle", size=10, colour="#34d399") + _lines(x + 233, 140, ["Front"], anchor="middle", size=10))
        parts.append(_lines(x + 126, 210, cap, anchor="middle", size=10.6))
    parts.append(_panel(24, 256, 380, 236, "UGLY DUCKLING STAGE, 8-9 YEARS (BROADBENT)"))
    tooth = '<g transform="translate({x},{y}) rotate({r})"><path d="M-14 0 L14 0 Q18 -22 9 -32 L3 -78 Q0 -84 -3 -78 L-9 -32 Q-18 -22 -14 0 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/></g>'
    parts.append(tooth.format(x=184, y=406, r=12) + tooth.format(x=240, y=406, r=-12) + tooth.format(x=140, y=402, r=16) + tooth.format(x=284, y=402, r=-16))
    parts.append('<path d="M126 322 Q132 296 146 300 Q158 312 148 334 Q138 346 128 340 Z M298 322 Q292 296 278 300 Q266 312 276 334 Q286 346 296 340 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/>')
    parts.append(_arrow(104, 324, 124, 324, colour="#fbbf24") + _arrow(320, 324, 300, 324, colour="#fbbf24") + _lines(70, 316, ["Canine"], anchor="middle", size=10.4) + _lines(356, 316, ["Canine"], anchor="middle", size=10.4))
    parts.append(_lines(212, 432, ["Canines push the lateral roots mesially", "Crowns diverge distally: midline spacing", "Self correcting when the canines erupt"], anchor="middle", size=10.6, step=18))
    parts.append(_card(416, 256, 186, 112, "LEEWAY SPACE", ["Upper 1.8 mm", "(0.9 each side)", "Lower 3.4 mm", "(1.7 each side)"], size=11, step=18) + _card(610, 256, 186, 112, "INCISAL LIABILITY", ["Upper about 7 mm", "Lower about 5 mm"], size=11, step=26))
    parts.append(_card(416, 380, 186, 112, "EARLY SHIFT", ["Early mixed dentition", "Uses the primate space"], size=10.8, step=26) + _card(610, 380, 186, 112, "LATE SHIFT", ["Late mixed dentition", "Uses the leeway space"], size=10.8, step=26))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch05_swallow():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>', _title(820, "INFANTILE AND MATURE SWALLOW (OAS p67-70)"),
             _panel(24, 48, 380, 240, "INFANTILE SWALLOW"), _panel(416, 48, 380, 240, "MATURE SWALLOW")]
    for ox, mature in ((24, False), (416, True)):
        # palate, soft palate; front is to the left
        parts.append(f'<path d="M{ox + 104} 128 Q{ox + 150} 92 {ox + 240} 100 L{ox + 262} 104" fill="none" stroke="#e2e8f0" stroke-width="3"/><path d="M{ox + 262} 104 Q{ox + 296} 112 {ox + 300} 142" fill="none" stroke="#f472b6" stroke-width="6" stroke-linecap="round"/>')
        parts.append(f'<path d="M{ox + 84} 92 Q{ox + 66} 116 {ox + 84} 138" fill="none" stroke="#fb7185" stroke-width="7" stroke-linecap="round"/><path d="M{ox + 84} {166 if mature else 184} Q{ox + 66} {190 if mature else 206} {ox + 84} {216 if mature else 228}" fill="none" stroke="#fb7185" stroke-width="7" stroke-linecap="round"/>')
        if mature:
            parts.append(f'<path d="M{ox + 100} 126 L{ox + 116} 122 L{ox + 108} 164 Z M{ox + 112} 206 L{ox + 126} 204 L{ox + 118} 160 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M{ox + 132} 184 Q{ox + 134} 124 {ox + 200} 112 Q{ox + 276} 108 {ox + 286} 158 Q{ox + 290} 206 {ox + 220} 212 Q{ox + 150} 214 {ox + 132} 184 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.6"/>')
        else:
            parts.append(f'<ellipse cx="{ox + 108}" cy="134" rx="13" ry="9" fill="#9d174d" stroke="#f472b6" stroke-width="1.5"/><ellipse cx="{ox + 112}" cy="196" rx="13" ry="9" fill="#9d174d" stroke="#f472b6" stroke-width="1.5"/><path d="M{ox + 80} 162 Q{ox + 96} 148 {ox + 140} 142 Q{ox + 220} 124 {ox + 270} 146 Q{ox + 292} 172 {ox + 264} 208 Q{ox + 190} 222 {ox + 146} 194 Q{ox + 122} 178 {ox + 88} 176 Q{ox + 76} 172 {ox + 80} 162 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.6"/>')
        parts.append(_lines(ox + 212, 172, ["Tongue"], anchor="middle", size=11) + _lines(ox + 340, 128, ["Soft", "palate"], anchor="middle", size=10.4, step=14, colour="#f472b6") + _lines(ox + 38, 158, ["Lips"], anchor="middle", size=10.4, colour="#fb7185"))
    parts.append(_lines(214, 252, ["Jaws apart, tongue between the gum pads", "Mandible held by VII nerve muscles and tongue"], anchor="middle", size=10.6, step=18))
    parts.append(_lines(606, 252, ["Teeth in occlusion, tongue within the arches", "Seen after a year of life"], anchor="middle", size=10.6, step=18))
    parts.append(_card(24, 300, 250, 162, "MASTICATION (MURPHY)", ["1. Preparatory", "2. Food contact", "3. Crushing", "4. Tooth contact", "5. Guiding", "6. Centric occlusion"], size=10.8, step=20))
    parts.append(_card(286, 300, 250, 162, "PHASES OF DEGLUTITION", ["1. Preparatory swallow", "2. Oral", "3. Pharyngeal: from faucial pillars", "4. Oesophageal: from the", "cricopharyngeal sphincter"], size=10.8, step=23))
    parts.append(_card(548, 300, 248, 162, "MOUTH BREATHING", ["Nasal obstruction", "Lowered mandible and tongue", "Muscular balance lost", "Narrow maxillary arch", "Posterior cross bite"], size=10.8, step=23))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch05_trajectories():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>', _title(820, "TRAJECTORIES OF FORCE AND BUCCINATOR MECHANISM (OAS p71-72)"),
             _panel(24, 48, 470, 340, "TRAJECTORIES, SIDE VIEW (FRONT TO THE RIGHT)"), _panel(506, 48, 290, 340, "BUCCINATOR MECHANISM, FROM ABOVE")]
    # skull outline
    parts.append('<path d="M196 236 Q92 232 84 160 Q88 84 210 78 Q318 78 338 134 Q344 150 340 164 L366 200 L348 210 Q350 226 344 242" fill="none" stroke="#94a3b8" stroke-width="2"/><ellipse cx="312" cy="170" rx="19" ry="17" fill="none" stroke="#94a3b8" stroke-width="1.6"/>')
    parts.append('<path d="M196 226 Q188 236 194 246 L214 318 Q222 334 250 342 L330 364 Q350 364 348 344 L346 282 L240 276 L226 236 Q218 226 212 238 Q204 222 196 226 Z" fill="#13223e" stroke="#94a3b8" stroke-width="2"/>')
    for i in range(7):
        x = 246 + i * 14
        parts.append(f'<rect x="{x}" y="243" width="13" height="17" rx="3" fill="#0b1329" stroke="#e2e8f0" stroke-width="1.2"/><rect x="{x}" y="262" width="13" height="17" rx="3" fill="#0b1329" stroke="#e2e8f0" stroke-width="1.2"/>')
    # fronto-nasal (yellow), malar-zygomatic (green), pterygoid (red), mandible (violet)
    parts.append(_arrow(332, 240, 338, 152, colour="#fbbf24", width=2.6))
    parts.append('<path d="M286 240 L280 212" stroke="#34d399" stroke-width="4"/>' + _arrow(280, 212, 206, 212, colour="#34d399", width=2.6) + _arrow(280, 212, 288, 146, colour="#34d399", width=2.6) + _arrow(280, 212, 328, 194, colour="#34d399", width=2.6))
    parts.append(_arrow(253, 240, 222, 190, colour="#fb7185", width=2.6))
    parts.append('<path d="M202 240 Q216 316 254 330 L344 354" fill="none" stroke="#a78bfa" stroke-width="2.8"/><path d="M262 282 L274 330 M286 282 L300 336 M310 282 L322 342" stroke="#a78bfa" stroke-width="1.8" stroke-dasharray="4,3"/>')
    parts.append(_lines(376, 146, ["Fronto-nasal"], size=10.6, colour="#fbbf24") + _lines(376, 176, ["Malar-zygomatic"], size=10.6, colour="#34d399") + _lines(168, 184, ["Pterygoid"], size=10.6, colour="#fb7185") + _lines(370, 320, ["Mandibular:", "condyle to condyle", "by the symphysis"], size=10.6, step=15, colour="#a78bfa") + _lines(120, 300, ["Condyle"], size=10.4) + '<path d="M164 294 L196 250" stroke="#94a3b8" stroke-width="1.2"/>')
    # buccinator, occlusal view
    parts.append('<path d="M580 290 Q572 104 651 100 Q730 104 722 290" fill="none" stroke="#fb7185" stroke-width="7"/><path d="M580 290 Q590 330 651 334 Q712 330 722 290" fill="none" stroke="#fbbf24" stroke-width="7"/>')
    parts.append('<path d="M604 270 Q600 130 651 126 Q702 130 698 270" fill="none" stroke="#e2e8f0" stroke-width="13" stroke-linecap="round" stroke-dasharray="1,16"/><path d="M622 290 Q614 156 651 152 Q688 156 680 290 Q651 304 622 290 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.5"/>')
    parts.append('<circle cx="580" cy="290" r="5" fill="#34d399"/><circle cx="722" cy="290" r="5" fill="#34d399"/><circle cx="651" cy="334" r="5" fill="#a78bfa"/>')
    parts.append(_lines(651, 226, ["Tongue"], anchor="middle", size=11) + _lines(651, 90, ["Lips"], anchor="middle", size=10.4, colour="#fb7185") + _lines(542, 200, ["Buccinator"], anchor="middle", size=10, colour="#fb7185") + _lines(544, 308, ["Pterygo-", "mandibular", "raphe"], anchor="middle", size=10, step=13, colour="#34d399") + _lines(752, 316, ["Superior", "constrictor"], anchor="middle", size=10, step=13, colour="#fbbf24") + _lines(651, 358, ["Pharyngeal tubercle"], anchor="middle", size=10.4, colour="#a78bfa"))
    parts.append(_arrow(668, 206, 690, 206, colour="#fbbf24") + _arrow(746, 206, 730, 206, colour="#fbbf24"))
    parts.append(_card(24, 400, 250, 104, "HORIZONTAL (MAXILLA)", ["Hard palate, palatal bones", "Orbital ridges, zygomatic arches", "Lesser wings of sphenoid"], size=10.6, step=20) + _card(286, 400, 250, 104, "BENNINGHOFF", ["Holes in a fresh skull turn", "linear on drying, along the", "bony trabeculae"], size=10.6, step=20) + _card(548, 400, 248, 104, "WOLFF'S LAW", ["Just enough bone, in the right shape", "Greatest economy of structure", "Example: the femur"], size=10.6, step=20))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch08_classification():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>', _title(820, "ETIOLOGY OF MALOCCLUSION: CLASSIFICATIONS (OAS p99-101)")]
    parts.append('<rect x="300" y="48" width="220" height="34" rx="8" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/>' + _lines(410, 70, ["GRABER"], anchor="middle", size=13))
    parts.append('<path d="M410 82 L410 96 M218 96 L602 96" stroke="#a78bfa" stroke-width="1.8"/>' + _arrow(218, 96, 218, 110, colour="#a78bfa") + _arrow(602, 96, 602, 110, colour="#a78bfa"))
    parts.append(_card(24, 112, 380, 206, "GENERAL FACTORS (BODY AS A WHOLE)", ["1. Heredity", "2. Congenital", "3. Environment: prenatal, postnatal", "4. Metabolic climate and disease", "5. Dietary problems", "6. Abnormal pressure habits", "7. Posture", "8. Trauma and accidents"], size=11, step=20))
    parts.append(_panel(416, 112, 380, 206, "LOCAL FACTORS (ONE OR MORE TEETH)"))
    parts.append(_lines(434, 158, ["1. Number", "2. Size", "3. Shape", "4. Labial frenum", "5. Premature loss", "6. Prolonged retention"], size=11, step=24) + _lines(610, 158, ["7. Delayed eruption", "8. Eruptive path", "9. Ankylosis", "10. Caries", "11. Restorations"], size=11, step=24))
    parts.append(_card(24, 332, 250, 172, "WHITE AND GARDINER", ["A. Dental base abnormalities", "B. Pre-eruption abnormalities", "C. Post-eruption abnormalities"], size=11, step=34))
    parts.append(_card(286, 332, 250, 172, "MOYER", ["1. Heredity", "2. Developmental defects", "3. Trauma   4. Physical agents", "5. Habits   6. Diseases", "7. Malnutrition"], size=11, step=24))
    parts.append(_card(548, 332, 248, 172, "GENE TRAITS (LUNDSTROM)", ["Tooth size, shape, number", "Arch dimensions", "Crowding and spacing", "Overjet, inter-arch variations", "Frenum"], size=11, step=24))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch08_general():
    parts = [_SVG_OPEN.format(w=820, h=500), '<rect width="820" height="500" fill="#0b1329" rx="12"/>', _title(820, "GENERAL FACTORS AND THEIR EFFECTS (OAS p101-113)"), _panel(24, 48, 772, 254, "CAUSE TO EFFECT")]
    rows = [("Forceps delivery", "Joint ankylosis", "Hypoplastic mandible"), ("Condylar fracture", "Growth retardation", "Facial asymmetry"), ("Milwaukee braces", "Support from the mandible", "Mandibular retardation"), ("Cerebral palsy", "Muscle inco-ordination", "Muscle balance upset"), ("Burn or cleft lip scar", "Restrictive tissue", "Growth restricted")]
    for i, (a, b, c) in enumerate(rows):
        y = 84 + i * 42
        for x, t, col in ((48, a, "#fbbf24"), (308, b, "#a78bfa"), (568, c, "#34d399")):
            parts.append(f'<rect x="{x}" y="{y}" width="204" height="31" rx="7" fill="#13223e" stroke="{col}" stroke-width="1.5"/>' + _lines(x + 102, y + 20, [t], anchor="middle", size=11))
        parts.append(_arrow(254, y + 15, 304, y + 15, colour="#94a3b8") + _arrow(514, y + 15, 564, y + 15, colour="#94a3b8"))
    parts.append(_card(24, 314, 250, 170, "CONGENITAL", ["Syphilis: Hutchinson's incisors,", "mulberry molars", "Rubella: hypoplasia, caries", "Cleidocranial dysostosis: extra", "teeth, short thin roots"], size=10.8, step=23))
    parts.append(_card(286, 314, 250, 170, "THYROID", ["Hypothyroidism: late eruption,", "deciduous teeth retained", "", "Hyperthyroidism: early eruption,", "osteoporosis"], size=10.8, step=23))
    parts.append(_card(548, 314, 248, 170, "PARATHYROID AND DIET", ["Hypo: delayed eruption, hypoplasia", "Hyper: mobile teeth,", "bone demineralized", "Rickets, scurvy, beriberi:", "severe malocclusion"], size=10.8, step=23))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch08_local():
    parts = [_SVG_OPEN.format(w=820, h=530), '<rect width="820" height="530" fill="#0b1329" rx="12"/>', _title(820, "LOCAL FACTORS (OAS p103-112)"),
             _panel(24, 48, 250, 200, "MESIODENS"), _panel(286, 48, 250, 200, "THICK LABIAL FRENUM"), _panel(548, 48, 248, 200, "DILACERATION")]
    inc = '<path d="M{a} 172 L{a} 146 Q{a} 128 {b} 122 L{c} 84 Q{d} 80 {e} 84 L{f} 122 Q{g} 128 {g} 146 L{g} 172 Q{d} 178 {a} 172 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>'
    for cx in (106, 192, 380, 442):
        parts.append(inc.format(a=cx - 24, b=cx - 14, c=cx - 5, d=cx, e=cx + 5, f=cx + 14, g=cx + 24))
    parts.append('<path d="M149 170 L138 134 Q142 98 149 92 Q156 98 160 134 Z" fill="#fbbf24" fill-opacity="0.35" stroke="#fbbf24" stroke-width="2"/>')
    parts.append(_lines(149, 206, ["Conical extra tooth, maxillary midline", "Crowding, rotation or midline spacing"], anchor="middle", size=10.4, step=18))
    parts.append('<path d="M396 78 Q411 100 406 160 L416 160 Q411 100 426 78 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.6"/><path d="M405 160 Q411 172 417 160 Z" fill="#f472b6"/>')
    parts.append(_lines(411, 206, ["Fibres reach the interdental papilla", "Positive blanch test, notched crest"], anchor="middle", size=10.4, step=18))
    parts.append('<path d="M640 172 L642 142 Q646 126 654 122 L664 104 Q690 88 712 92 L712 102 Q692 104 682 122 Q690 132 690 146 L688 172 Q664 178 640 172 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M665 172 L665 122 L706 96" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="5,3"/>')
    parts.append(_lines(672, 206, ["Angulation of crown and root", "Blow to a deciduous tooth"], anchor="middle", size=10.4, step=18))
    parts.append(_panel(24, 260, 380, 156, "EARLY LOSS OF DECIDUOUS SECOND MOLAR") + _panel(416, 260, 380, 156, "SUBMERGED (ANKYLOSED) TOOTH"))
    mol = lambda x, y, w, t, col="#e2e8f0": f'<path d="M{x} {y} Q{x + w / 2} {y + 7} {x + w} {y} L{x + w - 3} {y + 28} L{x + w - 9} {y + 60} L{x + w / 2} {y + 34} L{x + 9} {y + 60} L{x + 3} {y + 28} Z" fill="#13223e" stroke="{col}" stroke-width="1.6"/><text x="{x + w / 2}" y="{y + 23}" fill="#cbd5e1" font-size="11" text-anchor="middle">{t}</text>'
    parts.append('<g transform="rotate(9 262 330)">' + mol(234, 304, 58, "6", "#fbbf24") + '</g>' + mol(112, 304, 50, "D") + '<path d="M182 352 Q194 342 206 352 L204 372 Q194 380 184 372 Z" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.6"/>' + _lines(194, 367, ["5"], anchor="middle", size=10.5))
    parts.append(_arrow(230, 300, 188, 300, colour="#fbbf24", width=2.6) + _lines(214, 402, ["First permanent molar shifts forward; premolar blocked"], anchor="middle", size=10.4) + _lines(340, 330, ["Behind"], anchor="middle", size=10) + _lines(70, 330, ["Front"], anchor="middle", size=10))
    parts.append(mol(490, 304, 58, "") + mol(578, 322, 56, "", "#fb7185") + mol(664, 304, 58, "") + '<path d="M470 303 L742 303" stroke="#34d399" stroke-width="1.6" stroke-dasharray="5,3"/>' + _lines(606, 402, ["Root fused to bone: stays below the occlusal level"], anchor="middle", size=10.4))
    parts.append(_card(24, 428, 380, 88, "MISSING TEETH, MOST TO LEAST COMMON", ["Third molars, upper laterals, lower second premolars,", "lower incisors, upper second premolars"], size=10.8, step=20) + _card(416, 428, 380, 88, "RETAINED DECIDUOUS TEETH", ["Anteriors: successors erupt lingually or palatally", "Buccal: successors deflected or impacted"], size=10.8, step=20))
    parts.append('</svg>')
    return "".join(parts)


def _ch09_incisor(x, y, r, up=True):
    s = "1" if up else "-1"
    return f'<g transform="translate({x},{y}) rotate({r}) scale(1,{s})"><path d="M-3 0 Q-13 -26 -9 -44 L-2 -84 Q2 -88 6 -84 L11 -44 Q12 -20 3 0 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/></g>'


def _svg_ch09_thumb():
    parts = [_SVG_OPEN.format(w=820, h=490), '<rect width="820" height="490" fill="#0b1329" rx="12"/>', _title(820, "THUMB SUCKING: EFFECTS, PHASES AND HABIT BREAKER (OAS p115-120)"),
             _panel(24, 48, 380, 250, "EFFECT ON THE INCISORS (FRONT TO THE LEFT)"), _panel(416, 48, 380, 250, "PALATAL CRIB, FROM BELOW")]
    parts.append(_ch09_incisor(176, 170, 28) + _ch09_incisor(236, 214, 22, up=False))
    parts.append('<path d="M60 212 Q104 196 150 190 Q204 172 252 166 Q276 168 270 184 Q250 196 210 202 Q160 214 112 236 L74 252 Z" fill="#7f1d1d" fill-opacity="0.75" stroke="#fb7185" stroke-width="1.8"/>')
    parts.append(_arrow(178, 132, 142, 124, colour="#fbbf24") + _arrow(206, 262, 244, 262, colour="#fbbf24"))
    parts.append(_lines(96, 104, ["Uppers tip", "labially"], anchor="middle", size=10.6, step=15, colour="#fbbf24") + _lines(320, 246, ["Lowers tip", "lingually"], anchor="middle", size=10.6, step=15, colour="#fbbf24") + _lines(330, 176, ["Thumb"], anchor="middle", size=10.6, colour="#fb7185") + _lines(320, 112, ["Overjet up", "Anterior open bite"], anchor="middle", size=10.6, step=17))
    parts.append('<path d="M506 270 Q500 92 606 88 Q712 92 706 270" fill="none" stroke="#e2e8f0" stroke-width="15" stroke-linecap="round" stroke-dasharray="1,20"/>')
    for x in (506, 706):
        parts.append(f'<rect x="{x - 14}" y="222" width="28" height="30" rx="7" fill="#13223e" stroke="#fbbf24" stroke-width="3"/>')
    parts.append('<path d="M520 238 Q536 172 562 150 L650 150 Q676 172 692 238" fill="none" stroke="#34d399" stroke-width="2.6"/><path d="M570 150 L570 128 Q577 118 584 128 L584 150 M599 150 L599 128 Q606 118 613 128 L613 150 M628 150 L628 128 Q635 118 642 128 L642 150" fill="none" stroke="#34d399" stroke-width="2.6"/>')
    parts.append(_lines(606, 176, ["Crib behind the incisors"], anchor="middle", size=10.4, colour="#34d399") + _lines(606, 226, ["Fixed: soldered to", "molar bands (yellow)", "Removable: clasps"], anchor="middle", size=10.4, step=16))
    parts.append(_card(24, 310, 250, 164, "TRIDENT OF FACTORS", ["Duration", "Frequency", "Intensity"], size=11.5, step=32) + _card(286, 310, 250, 164, "PHASES", ["I: first three years, normal", "II: 3 - 6 1/2 years,", "clinically significant", "III: intractable, beyond the", "fourth or fifth year"], size=10.8, step=23) + _card(548, 310, 248, 164, "MANAGEMENT", ["Psychological: beta hypothesis", "Mechanical: habit breakers,", "bandaging thumb or elbow", "Chemical: pepper, quinine,", "asafetida"], size=10.8, step=23))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch09_tongue():
    parts = [_SVG_OPEN.format(w=820, h=480), '<rect width="820" height="480" fill="#0b1329" rx="12"/>', _title(820, "TONGUE THRUST: SIMPLE AND COMPLEX (OAS p120-121)"),
             _panel(24, 48, 380, 250, "SIMPLE TONGUE THRUST"), _panel(416, 48, 380, 250, "COMPLEX TONGUE THRUST")]
    for ox, gap in ((24, 0), (416, 24)):
        parts.append(_ch09_incisor(ox + 104, 160, 14) + _ch09_incisor(ox + 108, 196 + gap / 2, -12, up=False))
        parts.append(f'<path d="M{ox + 84} 176 Q{ox + 104} {166} {ox + 140} 160 Q{ox + 210} 132 {ox + 296} 146 Q{ox + 316} 180 {ox + 296} {216 + gap / 2} Q{ox + 200} 226 {ox + 140} 194 Q{ox + 104} 190 {ox + 84} 184 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.6"/>')
        for k in range(3):
            x = ox + 184 + k * 38
            yl = 182 + gap
            parts.append(f'<rect x="{x}" y="146" width="35" height="{35 if not gap else 28}" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><rect x="{x}" y="{yl}" width="35" height="32" rx="6" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/>')
        parts.append(_arrow(ox + 84, 180, ox + 42, 180, colour="#fbbf24", width=2.8))
    parts.append(_lines(370, 182, ["Teeth", "in contact"], anchor="middle", size=10.4, step=15, colour="#34d399") + _lines(752, 186, ["Teeth", "apart"], anchor="middle", size=10.4, step=15, colour="#fbbf24"))
    parts.append(_lines(278, 262, ["Anterior open bite", "Good intercuspation"], anchor="middle", size=10.6, step=18) + _lines(676, 262, ["Open bite diffuse or absent", "Occlusion may be poor"], anchor="middle", size=10.6, step=18))
    parts.append(_card(24, 310, 250, 154, "ETIOLOGY (FLETCHER)", ["Genetic, learned behavior", "Maturational", "Mechanical restrictions", "Neurological disturbance", "Psychogenic"], size=10.8, step=22) + _card(286, 310, 250, 154, "TYPES (TABLE 2)", ["I: Non-deforming", "II: Deforming anterior", "III: Deforming lateral", "IV: Anterior and lateral"], size=10.8, step=26) + _card(548, 310, 248, 154, "MANAGEMENT", ["Cribs or rakes", "Teach the correct swallow", "Tongue exercises", "Then correct the malocclusion"], size=10.8, step=26))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch09_mouth():
    parts = [_SVG_OPEN.format(w=820, h=490), '<rect width="820" height="490" fill="#0b1329" rx="12"/>', _title(820, "MOUTH BREATHING (OAS p122-124)"), _panel(24, 48, 270, 270, "ADENOID FACIES"), _panel(306, 48, 490, 270, "HOW MOUTH BREATHING CAUSES MALOCCLUSION")]
    parts.append('<path d="M159 82 Q216 84 214 160 Q212 236 186 274 Q159 300 132 274 Q106 236 104 160 Q102 84 159 82 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/><ellipse cx="136" cy="154" rx="10" ry="5" fill="#0b1329" stroke="#94a3b8" stroke-width="1.4"/><ellipse cx="182" cy="154" rx="10" ry="5" fill="#0b1329" stroke="#94a3b8" stroke-width="1.4"/><path d="M156 156 L153 198 Q159 204 165 198 L162 156" fill="none" stroke="#94a3b8" stroke-width="1.5"/>')
    parts.append('<path d="M136 226 Q159 212 182 226 Q180 252 159 254 Q138 252 136 226 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="2"/><path d="M146 224 L172 224 L172 236 Q166 240 159 236 Q152 240 146 236 Z" fill="#e2e8f0"/>')
    parts.append(_lines(62, 130, ["Long", "narrow", "face"], anchor="middle", size=10.2, step=14) + _lines(254, 176, ["Narrow", "nose"], anchor="middle", size=10.2, step=14) + _lines(62, 226, ["Short", "upper lip"], anchor="middle", size=10.2, step=14) + _lines(254, 230, ["Flared", "incisors"], anchor="middle", size=10.2, step=14))
    for y, t, col in ((82, "Nasal obstruction, habit or short upper lip", "#fbbf24"), (128, "Mandible lowered, tongue down and forward, head tipped back", "#a78bfa"), (174, "Oro-facial equilibrium upset", "#a78bfa"), (220, "Unrestricted buccinator activity", "#fb7185"), (266, "Narrow upper arch, posterior cross bite, long face", "#34d399")):
        parts.append(f'<rect x="336" y="{y}" width="430" height="30" rx="7" fill="#13223e" stroke="{col}" stroke-width="1.5"/>' + _lines(551, y + 20, [t], anchor="middle", size=11))
        if y < 266:
            parts.append(_arrow(551, y + 31, 551, y + 45, colour="#94a3b8"))
    parts.append(_card(24, 330, 250, 144, "TYPES", ["Obstructive", "Habitual", "Anatomic"], size=11.5, step=28) + _card(286, 330, 250, 144, "DIAGNOSIS", ["History", "Mirror test, water test", "Cephalometrics", "Rhinomanometry"], size=11, step=24) + _card(548, 330, 248, 144, "MANAGEMENT", ["E.N.T. referral", "Vestibular screen or", "adhesive tapes", "Rapid maxillary expansion"], size=11, step=24))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch09_bruxism():
    parts = [_SVG_OPEN.format(w=820, h=440), '<rect width="820" height="440" fill="#0b1329" rx="12"/>', _title(820, "BRUXISM, LIP BITING AND NUT NOTCH (OAS p124-126)"),
             _panel(24, 48, 250, 220, "BRUXISM: WEAR FACETS"), _panel(286, 48, 250, 220, "LIP BITING"), _panel(548, 48, 248, 220, "NUT NOTCH")]
    for k in range(3):
        x = 62 + k * 60
        parts.append(f'<path d="M{x} 94 L{x + 54} 94 L{x + 52} 142 L{x + 2} 142 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M{x + 2} 156 L{x + 52} 156 L{x + 54} 204 L{x} 204 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M{x + 2} 142 L{x + 52} 142 M{x + 2} 156 L{x + 52} 156" stroke="#fbbf24" stroke-width="3.4"/>')
    parts.append(_lines(149, 230, ["Flattened cusps (yellow)", "Fractures, mobility, muscle pain"], anchor="middle", size=10.4, step=18))
    parts.append(_ch09_incisor(388, 162, 24) + _ch09_incisor(468, 158, 16, up=False))
    parts.append('<path d="M330 224 Q340 186 380 180 Q404 176 414 152 Q428 146 430 162 Q428 196 400 210 Q384 220 382 232 Z" fill="#7f1d1d" stroke="#fb7185" stroke-width="1.8"/>')
    parts.append(_lines(330, 168, ["Lower", "lip"], anchor="middle", size=10.4, step=14, colour="#fb7185") + _lines(490, 104, ["Uppers", "procline"], anchor="middle", size=10.4, step=14) + _lines(496, 216, ["Lowers", "retrocline"], anchor="middle", size=10.4, step=14) + _lines(411, 256, ["Intercepted with a lip bumper"], anchor="middle", size=10.4))
    parts.append('<path d="M612 196 Q606 150 620 120 L640 84 L664 84 Q672 128 668 196 L650 196 L640 176 L630 196 Z M676 196 Q672 128 680 84 L704 84 L724 120 Q738 150 732 196 L714 196 L704 176 L694 196 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.6"/><path d="M630 196 L640 176 L650 196 M694 196 L704 176 L714 196" fill="none" stroke="#fbbf24" stroke-width="3"/>')
    parts.append(_lines(672, 226, ["Notched incisal edges", "Cracking open hard nuts"], anchor="middle", size=10.4, step=18))
    parts.append(_card(24, 280, 250, 144, "CAUSES OF BRUXISM", ["Psychological, emotional stress", "Occlusal interference", "Pericoronitis, periodontal pain"], size=10.8, step=27) + _card(286, 280, 250, 144, "TREATMENT OF BRUXISM", ["Counselling, relaxation", "Occlusal adjustment", "Night guards"], size=10.8, step=27) + _card(548, 280, 248, 144, "NAIL BITING", ["No gross malocclusion", "Rotation, incisal wear,", "minor crowding"], size=10.8, step=27))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch10_hld():
    parts = [_SVG_OPEN.format(w=820, h=520), '<rect width="820" height="520" fill="#0b1329" rx="12"/>', _title(820, "PREVALENCE, HLD INDEX AND TPI (OAS p127-130)"),
             _panel(24, 48, 380, 290, "PREVALENCE OF MALOCCLUSION (%)"), _panel(416, 48, 380, 290, "HLD INDEX SCORING (DRAKER, 1960)")]
    for i, (t, v) in enumerate((("Delhi, 1968", 90), ("Brazil", 75.8), ("China", 67.82), ("Lebanon", 59.5), ("Madras, 1965", 19.6))):
        y = 90 + i * 44
        parts.append(_lines(44, y + 17, [t], size=11) + f'<rect x="136" y="{y}" width="{v * 2.2:.1f}" height="25" rx="4" fill="#4c1d95" stroke="#a78bfa" stroke-width="1.4"/>' + _lines(144 + v * 2.2, y + 17, [f"{v:g}"], size=11, colour="#fbbf24"))
    parts.append(_lines(214, 324, ["Survey groups and methods differ between studies (extra)"], anchor="middle", size=10))
    for i, (t, v) in enumerate((("Cleft palate", "15"), ("Severe traumatic deviations", "15"), ("Overjet", "mm"), ("Overbite", "mm"), ("Mandibular protrusion", "mm x 5"), ("Open bite", "mm x 4"), ("Ectopic eruption, each anterior tooth", "x 3"), ("Anterior crowding", "arch by arch"))):
        y = 84 + i * 26
        parts.append(f'<path d="M436 {y + 21} L776 {y + 21}" stroke="#334155" stroke-width="1"/>' + _lines(440, y + 15, [t], size=11) + _lines(772, y + 15, [v], size=11, colour="#fbbf24", anchor="end"))
    parts.append(_lines(606, 320, ["13 (tentative) and over: physical handicap"], anchor="middle", size=11.4, colour="#34d399"))
    parts.append(_panel(24, 350, 512, 154, "TPI SCORE RANGES (GRAINGER, 1967)"))
    for x, w, t, r, col in ((52, 150, "LOW", "0 - 2.5", "#34d399"), (206, 140, "MIDDLE", "2.5 - 4.5", "#fbbf24"), (350, 158, "HIGH", "Above 4.5", "#fb7185")):
        parts.append(f'<rect x="{x}" y="394" width="{w}" height="40" rx="6" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="1.8"/>' + _lines(x + w / 2, 419, [t], anchor="middle", size=12) + _lines(x + w / 2, 454, [r], anchor="middle", size=11.4, colour=col))
    parts.append(_lines(280, 484, ["Ten manifestations, seven syndromes"], anchor="middle", size=10.8))
    parts.append(_card(548, 350, 248, 154, "HLD CODES", ["O: absent    X: present", "M: mixed dentition", "A: clinical approval", "D: clinical disapproval"], size=11, step=26))
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch10_timeline():
    parts = [_SVG_OPEN.format(w=820, h=470), '<rect width="820" height="470" fill="#0b1329" rx="12"/>', _title(820, "INDICES OF OCCLUSION, 1951 TO 1968 (OAS p130-132)"), _panel(24, 48, 772, 262, "TIMELINE (NOT TO SCALE)"), _arrow(40, 178, 786, 178, colour="#64748b")]
    items = (("1951", ["Master and", "Frankel"]), ("1959", ["Malalignment", "Vankirk, Pennel"]), ("1960", ["HLD Index", "Draker"]), ("1960-61", ["Severity Estimate", "Grainger"]), ("1961", ["Occlusal Feature", "Poulton, Aaronson"]), ("1966", ["Occlusal Index", "Summers"]), ("1967", ["Treatment Priority", "Grainger"]), ("1968", ["Assessment Record", "Salzmann"]))
    for i, (yr, t) in enumerate(items):
        x = 94 + i * 90
        up = i % 2 == 0
        by = 92 if up else 218
        parts.append(f'<circle cx="{x}" cy="178" r="6" fill="#8b5cf6"/><path d="M{x} {172 if up else 184} L{x} {150 if up else 218}" stroke="#a78bfa" stroke-width="1.4"/><rect x="{x - 59}" y="{by}" width="118" height="58" rx="8" fill="#13223e" stroke="#a78bfa" stroke-width="1.4"/>')
        parts.append(_lines(x, by + 16, [yr], anchor="middle", size=11.4, colour="#fbbf24") + _lines(x, by + 33, t, anchor="middle", size=10.4, step=15))
    parts.append(_card(24, 322, 250, 132, "MEASUREMENTS / SYNDROMES", ["Severity Estimate: 7 / 6", "Occlusal Index: 9 / 7", "Treatment Priority: 11 / 7"], size=11, step=27) + _card(286, 322, 250, 132, "MALALIGNMENT LIMITS", ["Displacement: 1.5 mm", "Rotation: 45 degrees"], size=11, step=30) + _card(548, 322, 248, 132, "SALZMANN: THREE PARTS", ["Intra-arch deviation", "Interarch deviation", "Six dento-facial deformities"], size=11, step=27))
    parts.append('</svg>')
    return "".join(parts)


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
    if "dx_ch11_diagnostic_aids_case_history" in ch_id:
        return _svg_ch11_aids()
    if "dx_ch11_extraoral_intraoral_examination" in ch_id:
        return _svg_ch11_profile()
    if "dx_ch11_functional_examination" in ch_id:
        return _svg_ch11_functional()
    if "dx_ch11_records_models_radiographs" in ch_id:
        return _svg_ch11_records()
    if "dx_ch11_recent_advances_diagnostic_aids" in ch_id:
        return _svg_ch11_advances()
    if "dx_ch12_cephalometrics_intro_errors" in ch_id:
        return _svg_ch12_cephalostat()
    if "dx_ch12_landmarks_planes" in ch_id:
        return _svg_ch12_landmarks()
    if "dx_ch12_downs_analysis" in ch_id:
        return _svg_ch12_downs()
    if "dx_ch12_steiner_tweed_wits" in ch_id:
        return _svg_ch12_tweed_wits()
    if "dx_ch13_maturity_hand_wrist_anatomy" in ch_id:
        return _svg_ch13_hand_wrist()
    if "dx_ch13_hand_wrist_methods" in ch_id:
        return _svg_ch13_growth_curve()
    if "dx_ch13_cervical_vertebrae_tooth_mineralization" in ch_id:
        return _svg_ch13_cvmi()
    if "dx_ch14_carey_ashley_howe" in ch_id:
        return _svg_ch14_carey_howe()
    if "dx_ch14_pont_linder_harth_korkhaus" in ch_id:
        return _svg_ch14_pont()
    if "dx_ch14_bolton_mixed_dentition" in ch_id:
        return _svg_ch14_bolton_moyers()
    if "biomech_ch15_physiologic_histology_tooth_movement" in ch_id:
        return _svg_ch15_pressure_tension()
    if "biomech_ch15_optimum_force_hyalinization_phases" in ch_id:
        return _svg_ch15_phases()
    if "biomech_ch15_theories_tooth_movement" in ch_id:
        return _svg_ch15_theories()
    if "biomech_ch15_bone_deposition_resorption_biochemistry" in ch_id:
        return _svg_ch15_biochem()
    if "biomech_ch16_force_couple_resistance_moment" in ch_id:
        return _svg_ch16_mechanics()
    if "biomech_ch16_types_tooth_movement_force" in ch_id:
        return _svg_ch16_movements()
    if "biomech_ch17_anchorage_sources_classification" in ch_id:
        return _svg_ch17_sources()
    if "biomech_ch17_types_reinforcement_planning" in ch_id:
        return _svg_ch17_types()
    if "biomech_ch18_age_factor" in ch_id:
        return _svg_ch18_age()
    if "prev_ch19_preventive_procedures" in ch_id:
        return _svg_ch19_preventive()
    if "prev_ch19_space_maintainers_classification_removable" in ch_id:
        return _svg_ch19_space_loss()
    if "prev_ch19_fixed_space_maintainers_planning" in ch_id:
        return _svg_ch19_fixed()
    if "prev_ch20_interceptive_serial_extraction" in ch_id:
        return _svg_ch20_serial()
    if "prev_ch20_crossbite_habits_space_regaining" in ch_id:
        return _svg_ch20_crossbite_regainer()
    if "prev_ch20_exercises_skeletal_interception_barriers" in ch_id:
        return _svg_ch20_skeletal()
    if "space_ch21_methods_proximal_stripping" in ch_id:
        return _svg_ch21_stripping()
    if "space_ch21_molar_distalization" in ch_id:
        return _svg_ch21_distalization()
    if "space_ch22_rme_indications_effects" in ch_id:
        return _svg_ch22_effects()
    if "space_ch22_rme_appliances_activation" in ch_id:
        return _svg_ch22_expanders()
    if "space_ch22_slow_expansion" in ch_id:
        return _svg_ch22_slow()
    if "space_ch23_extraction_need_controversy" in ch_id:
        return _svg_ch23_need()
    if "space_ch23_choice_incisors_canines_premolars" in ch_id:
        return _svg_ch23_premolars()
    if "space_ch23_molars_balancing_compensating" in ch_id:
        return _svg_ch23_balance()
    if "appl_ch24_general_concepts" in ch_id:
        return _svg_ch24_tree()
    if "appl_ch25_action_components_clasps" in ch_id:
        return _svg_ch25_clasps()
    if "appl_ch25_labial_bows" in ch_id:
        return _svg_ch25_bows()
    if "appl_ch25_springs_canine_retractors" in ch_id:
        return _svg_ch25_springs()
    if "appl_ch25_screws_baseplate_management" in ch_id:
        return _svg_ch25_baseplate()
    if "appl_ch26_movements_banding_bonding" in ch_id:
        return _svg_ch26_movements()
    if "appl_ch26_passive_components" in ch_id:
        return _svg_ch26_brackets()
    if "appl_ch26_active_components" in ch_id:
        return _svg_ch26_elastics()
    if "appl_ch26_techniques_stages" in ch_id:
        return _svg_ch26_bends()
    if "appl_ch27_functional_general_principles" in ch_id:
        return _svg_ch27_general()
    if "appl_ch27_vestibular_screen_lip_bumper" in ch_id:
        return _svg_ch27_screen()
    if "appl_ch27_activator_modifications" in ch_id:
        return _svg_ch27_modifications()
    if "appl_ch27_activator" in ch_id:
        return _svg_ch27_activator()
    if "appl_ch27_function_regulator_frankel" in ch_id:
        return _svg_ch27_frankel()
    if "appl_ch27_bionator_twin_block" in ch_id:
        return _svg_ch27_bionator_twin()
    if "appl_ch27_herbst_jasper_jumper" in ch_id:
        return _svg_ch27_fixed_functional()
    if "appl_ch28_orthopaedic_force_head_gear" in ch_id:
        return _svg_ch28_facebow()
    if "appl_ch28_head_gear_types_uses" in ch_id:
        return _svg_ch28_headgear()
    if "appl_ch28_face_mask" in ch_id:
        return _svg_ch28_facemask()
    if "appl_ch28_chin_cup" in ch_id:
        return _svg_ch28_chincup()
    if "corr_ch29_goals_incisor_relationship" in ch_id:
        return _svg_ch29_incisors()
    if "corr_ch29_space_extraction_anchorage_retention" in ch_id:
        return _svg_ch29_extraction()
    if "corr_ch30_midline_diastema" in ch_id:
        return _svg_ch30_diastema()
    if "corr_ch30_spacing_crowding_rotations" in ch_id:
        return _svg_ch30_rotations()
    if "corr_ch31_class_ii_division_1" in ch_id:
        return _svg_ch31_flow()
    if "corr_ch31_class_ii_division_2" in ch_id:
        return _svg_ch31_div2()
    if "corr_ch32_class_iii_malocclusion" in ch_id:
        return _svg_ch32_flow()
    if "corr_ch33_open_bite" in ch_id:
        return _svg_ch33_openbite()
    if "corr_ch34_crossbite_classification_etiology" in ch_id:
        return _svg_ch34_types()
    if "corr_ch34_crossbite_management" in ch_id:
        return _svg_ch34_appliances()
    if "corr_ch35_deep_bite" in ch_id:
        return _svg_ch35_deepbite()
    if "corr_ch36_cleft_embryology_classification" in ch_id:
        return _svg_ch36_classification()
    if "corr_ch36_cleft_management" in ch_id:
        return _svg_ch36_stages()
    if "surg_ch37_minor_procedures" in ch_id:
        return _svg_ch37_minor()
    if "surg_ch37_orthognathic_surgery" in ch_id:
        return _svg_ch37_orthognathic()
    if "surg_ch38_retention_relapse" in ch_id:
        return _svg_ch38_relapse()
    if "surg_ch38_retainers" in ch_id:
        return _svg_ch38_retainers()
    if "misc_ch39_soldering_welding" in ch_id:
        return _svg_ch39_joining()
    if "misc_ch39_study_models" in ch_id:
        return _svg_ch39_models()
    if "misc_ch39_acrylization" in ch_id:
        return _svg_ch39_acrylic()
    if "misc_ch40_basis_of_genetics" in ch_id:
        return _svg_ch40_basis()
    if "misc_ch40_genetics_in_orthodontics" in ch_id:
        return _svg_ch40_ortho()
    if "misc_ch41_computers_applications" in ch_id:
        return _svg_ch41_system()
    if "misc_ch41_computerized_cephalometrics" in ch_id:
        return _svg_ch41_ceph()
    if "misc_ch42_adult_scope_diagnosis" in ch_id:
        return _svg_ch42_scope()
    if "misc_ch42_adult_treatment" in ch_id:
        return _svg_ch42_resistance()
    if "intro_ch01_definition_aims_scope" in ch_id:
        return _svg_ch01_triad()
    if "intro_ch01_history_of_orthodontics" in ch_id:
        return _svg_ch01_history()
    if "growth_ch02_definitions_factors_concepts" in ch_id:
        return _svg_ch02_scammon()
    if "growth_ch02_methods_of_studying_growth" in ch_id:
        return _svg_ch02_implants()
    if "growth_ch02_bone_growth_osteogenesis" in ch_id:
        return _svg_ch02_bone()
    if "growth_ch02_theories_of_growth" in ch_id:
        return _svg_ch02_theories()
    if "growth_ch03_cranial_base" in ch_id:
        return _svg_ch03_base()
    if "growth_ch03_prenatal_maxilla_palate" in ch_id:
        return _svg_ch03_palate()
    if "growth_ch03_prenatal_mandible" in ch_id:
        return _svg_ch03_meckel()
    if "growth_ch03_postnatal_maxilla" in ch_id:
        return _svg_ch03_maxilla()
    if "growth_ch03_postnatal_mandible" in ch_id:
        return _svg_ch03_mandible()
    if "growth_ch04_tooth_development_gum_pads" in ch_id:
        return _svg_ch04_gumpads()
    if "growth_ch04_deciduous_permanent_chronology" in ch_id:
        return _svg_ch04_deciduous()
    if "growth_ch04_mixed_dentition" in ch_id:
        return _svg_ch04_mixed()
    if "growth_ch05_oral_functions" in ch_id:
        return _svg_ch05_swallow()
    if "growth_ch05_buccinator_trajectories" in ch_id:
        return _svg_ch05_trajectories()
    if "occ_ch08_classification_heredity" in ch_id:
        return _svg_ch08_classification()
    if "occ_ch08_general_factors" in ch_id:
        return _svg_ch08_general()
    if "occ_ch08_local_factors" in ch_id:
        return _svg_ch08_local()
    if "occ_ch09_thumb_sucking" in ch_id:
        return _svg_ch09_thumb()
    if "occ_ch09_tongue_thrust" in ch_id:
        return _svg_ch09_tongue()
    if "occ_ch09_mouth_breathing" in ch_id:
        return _svg_ch09_mouth()
    if "occ_ch09_bruxism_lip_nail_biting" in ch_id:
        return _svg_ch09_bruxism()
    if "occ_ch10_prevalence_hld_tpi" in ch_id:
        return _svg_ch10_hld()
    if "occ_ch10_summary_of_indices" in ch_id:
        return _svg_ch10_timeline()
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
    "dx_ch11_diagnostic_aids_case_history": {
        "title": "A Detective's Basic Kit and Specialist Lab",
        "analogy": "Every case starts with the detective's basic kit - interview, look around, take casts and a few photos and films. Only some cases go to the specialist lab for cephalograms, muscle recordings or hormone tests. The interview (case history) often names the suspect before any lab report arrives."
    },
    "dx_ch11_extraoral_intraoral_examination": {
        "title": "Reading a Building From the Street",
        "analogy": "Before opening the door you read the facade: its overall shape (head and face type), whether the front is flat, bulging or hollow (profile), whether the floors are evenly stacked (facial thirds) and whether the porch roof slopes correctly (nasolabial angle). Then you step inside and check each room - tongue, palate, gums, frena and every tooth."
    },
    "dx_ch11_functional_examination": {
        "title": "Watching the Machine Run, Not Just Parked",
        "analogy": "A car can look perfect parked yet pull to one side when driven. The functional examination runs the machine: where the jaw idles (rest position and its 3 mm gap), which way it travels to close, how air flows, how the hinge sounds and opens, and how the tongue behaves in swallowing and speech."
    },
    "dx_ch11_records_models_radiographs": {
        "title": "The Case File",
        "analogy": "Models are a 3-D copy of the crime scene you can turn in your hands, a set-up is a rehearsal of the planned rearrangement, photographs record the outside, EMG listens to the muscles, and each radiograph is a different camera angle - close-up periapicals, a wide-angle panoramic and a fixed-tripod cephalogram for repeatable comparison."
    },
    "dx_ch11_recent_advances_diagnostic_aids": {
        "title": "Upgrading the Camera",
        "analogy": "Each advance fixes one limit of the plain film: xeroradiography sharpens the outlines, the Digi Graph measures without any X-rays, subtraction shows only what changed between two pictures, holography adds depth, photocephalometry overlays the face on the skull, and cineradiography turns the still picture into a movie of swallowing."
    },
    "dx_ch12_cephalometrics_intro_errors": {
        "title": "The Fixed Tripod Photograph",
        "analogy": "A cephalostat is a tripod bolted to the floor with the subject's head clamped at the same spot every visit: ear rods stop it turning, the orbital pointer stops it nodding, and the camera always stands 5 feet away. Only then can this year's picture be laid over last year's and every change be trusted as real growth or treatment, not a change of pose."
    },
    "dx_ch12_landmarks_planes": {
        "title": "Survey Pegs and String Lines",
        "analogy": "Landmarks are survey pegs knocked into the skull outline; planes are the strings stretched between two pegs. A good peg is easy to find and lands in the same place every time - porion is the peg that keeps getting lost, while sella and gnathion are pegs the surveyor has to construct by measurement."
    },
    "dx_ch12_downs_analysis": {
        "title": "Measuring the Face Against a Level Floor",
        "analogy": "Downs lays a spirit level along the Frankfort plane and measures how the chin, the jaw floor, the growth axis and the bite slope lean against it - like judging a house by how its walls and roof tilt from level ground. Every reading has its normal tilt, and a lean one way or the other names the problem."
    },
    "dx_ch12_steiner_tweed_wits": {
        "title": "Three Rulers for One Question",
        "analogy": "Steiner measures from a fixed lamp post at nasion; but if that post is itself set too far forward or back the readings mislead, so Wits drops two plumb lines onto the bite plane instead and simply asks which lands further forward. Tweed builds a triangle on the floor (FH), the jaw base and the lower incisor, and asks whether the incisor stands upright enough for a stable result."
    },
    "dx_ch13_maturity_hand_wrist_anatomy": {
        "title": "A Birth Certificate Versus a Body Clock",
        "analogy": "The date of birth is a calendar; the skeleton keeps its own clock. The hand-wrist is a clock face crowded with small bones whose hands - each epiphysis growing equal, then capping, then fusing - move in a set order, so reading them tells how far through growth a child really is."
    },
    "dx_ch13_hand_wrist_methods": {
        "title": "Milestones Along a Mountain Road",
        "analogy": "The pubertal spurt is a climb to a summit and down again. Bjork's nine stages are milestones on that road: the sesamoid appearing is the sign that the climb has begun, the caps forming over the finger bones say you are at the summit, and the radius fusing says the road has ended. Singer, Fishman and Hagg simply post their own milestones on the same road."
    },
    "dx_ch13_cervical_vertebrae_tooth_mineralization": {
        "title": "Bricks That Change Shape",
        "analogy": "The neck vertebrae are like bricks that start as wedges, become rectangles and end as squares, while their bottom edges, flat at first, are scooped out one brick at a time from the top down. Count how many bricks are scooped and how square they are, and you know how much growing is left."
    },
    "dx_ch14_carey_ashley_howe": {
        "title": "Measuring the Shelf Before Buying the Books",
        "analogy": "Carey runs a tape (the brass wire) along the shelf and adds up the widths of the books meant to stand on it; the shortfall decides whether you shave the books (stripping) or remove one or two (premolar extraction). Ashley Howe asks instead whether the wall behind the shelf is wide enough - the basal bone width - because a shelf cannot safely be widened beyond its wall."
    },
    "dx_ch14_pont_linder_harth_korkhaus": {
        "title": "Predicting the Room From the Front Door",
        "analogy": "Pont measures the four front incisors - the front door - and from that predicts how wide the rooms behind (premolar and molar widths) ought to be. If the rooms are narrower than predicted, they need widening. Linder Harth simply changes one of the multipliers, and Korkhaus also checks how far forward the front door juts out."
    },
    "dx_ch14_bolton_mixed_dentition": {
        "title": "A Matched Lid and Box, and Parking for Cars Not Yet Arrived",
        "analogy": "Bolton checks that the lower teeth (the box) and upper teeth (the lid) are cut to matching sizes - if one is too big, they never close neatly. Moyers is a parking plan for cars still on the way: from the size of the four lower incisors already parked, a chart predicts how long the canine and premolar cars will be, and you check whether the bay between the lateral incisor and first molar is long enough."
    },
    "biomech_ch15_physiologic_histology_tooth_movement": {
        "title": "A Post Pushed Through Wet Sand",
        "analogy": "Push a post through firm wet sand and it will not budge; but if the sand in front is quietly removed while sand is packed in behind, the post walks forward. Osteoclasts clear the bone ahead of the tooth and osteoblasts fill in behind it. Push too hard and you crush the cushion in front so badly that the removal crew cannot reach the face, and they have to dig round behind it instead."
    },
    "biomech_ch15_optimum_force_hyalinization_phases": {
        "title": "Leaning on a Garden Hose",
        "analogy": "The ligament's blood vessels are like a garden hose: lean on it gently (about capillary pressure) and water still flows, so the cells keep working. Stand on it and the flow stops - that patch dies and turns glassy (hyalinized), and nothing moves until the crew clears it away. That waiting time is the lag phase: short with a light lean, long with a heavy stamp."
    },
    "biomech_ch15_theories_tooth_movement": {
        "title": "Three Ways to Hear the Push",
        "analogy": "The bone hears the push in three ways. Schwarz says it feels being squeezed or stretched; Bien says it notices the water being wrung out of a sponge and the pipes kinking; the piezoelectric view says the bent bone hums with tiny electric charges, negative on the hollow side to build, positive on the bulging side to remove - a hum that fades even while you keep pushing."
    },
    "biomech_ch15_bone_deposition_resorption_biochemistry": {
        "title": "A Message Relay to the Building Crew",
        "analogy": "The force is a phone call. The first messengers (PTH, prostaglandins, neurotransmitters) carry it to the door of the cell, the second messengers (cAMP, cGMP, calcium) pass it inside, and the cell sends out two crews: demolition (osteoclasts with acid and Cathepsin) on one side and builders (osteoblasts laying osteoid that hardens into bundle and then lamellar bone) on the other."
    },
    "biomech_ch16_force_couple_resistance_moment": {
        "title": "A Fence Post in the Ground",
        "analogy": "A fence post set in soil has a balance point below ground - its centre of resistance. Push exactly through that point and the whole post slides; push at the top and it tilts, and the higher you push or the harder, the bigger the twisting effect (the moment). Two hands pushing opposite ways on either side simply spin it on the spot - that is a couple. A longer post or deeper soil moves the balance point."
    },
    "biomech_ch16_types_tooth_movement_force": {
        "title": "Swinging a Door, Sliding a Drawer, and Three Ways of Pushing",
        "analogy": "Tipping is a door swinging on a hinge - the hinge at the root tip (controlled) or near the middle (uncontrolled); translation is a drawer sliding straight out; intrusion and extrusion push the drawer in or pull it up. As for pushing: a gentle steady lean (continuous), a hard shove that fades away (intermittent), or a firm push only at certain hours each night (interrupted)."
    },
    "biomech_ch17_anchorage_sources_classification": {
        "title": "A Rowing Boat Pushing Off a Pier",
        "analogy": "To push a small boat away you brace against something that should not move - a pier. Every push sends an equal push back into the pier (Newton's third law). Teeth with big, many, long or triangular roots are sturdy piers; an ankylosed tooth is a pier set in concrete. When no pier in the mouth is strong enough, you brace against the head, the neck or the forehead and chin instead."
    },
    "biomech_ch17_types_reinforcement_planning": {
        "title": "Tug of War and Extra Team Members",
        "analogy": "Reciprocal anchorage is a tug of war between two equal teams - both move to the middle, which is exactly what is wanted in closing a gap. When one side must not move, you give it more players (more teeth), tie its members together (transpalatal arch), or bring in help from outside the arena (headgear). The plan states how far the anchor team may be dragged: no more than a quarter of the gap, up to half, or more than half."
    },
    "biomech_ch18_age_factor": {
        "title": "Shaping a Sapling Versus Moving a Grown Tree",
        "analogy": "A sapling can be guided with a stake while it grows - its growth does much of the work, and its soft wood bends easily. A grown tree can only have its branches moved, slowly, or be cut and re-set (surgery). Some childhood bends straighten by themselves, and an old tree with weak roots moves easily but holds nothing else in place."
    },
    "prev_ch19_preventive_procedures": {
        "title": "Servicing the Car Before It Breaks Down",
        "analogy": "Preventive orthodontics is routine servicing: clean the teeth, repair the small holes, take out the spare part that does not belong, and check that every quadrant is running to the same timetable. Interceptive orthodontics is pulling over when the warning light has already come on. The garage and the tools are often the same; only the timing differs."
    },
    "prev_ch19_space_maintainers_classification_removable": {
        "title": "A Coat on the Cinema Seat",
        "analogy": "A deciduous molar keeps the seat for its premolar. If it leaves early and nobody puts a coat on the seat, the big neighbour behind - the first permanent molar - slides across, and the premolar arrives to find no place. A space maintainer is that coat; a removable one can be lifted off and cleaned, but it only works if the child keeps it there."
    },
    "prev_ch19_fixed_space_maintainers_planning": {
        "title": "Props Holding a Gap in a Wall",
        "analogy": "Each fixed maintainer is a prop suited to the gap: one missing brick needs a small strut (band and loop), several missing bricks need a beam running round the whole wall (lingual arch), and a gap at the very end, with the next block still buried, needs a guide pushed into the ground (distal shoe). Put the prop in quickly, because most of the gap closes in the first six months."
    },
    "prev_ch20_interceptive_serial_extraction": {
        "title": "Thinning a Row of Seedlings",
        "analogy": "Too many seedlings in a short tray will all grow crooked. The gardener removes some early, in a fixed order, and the rest lean naturally into the gaps. Serial extraction does the same: planned removal lets erupting teeth drift into place by themselves. Pull the wrong seedling at the wrong time and the row closes up the wrong way."
    },
    "prev_ch20_crossbite_habits_space_regaining": {
        "title": "A Door Caught on the Wrong Side of Its Frame",
        "analogy": "An upper incisor behind a lower one is a door that has swung to the wrong side of the frame: every time it closes it is pushed further wrong, so it never frees itself. You ask why it is stuck - the door itself, something wedged in the hinge, or a crooked frame - before reaching for a tool. A space regainer is the car jack that opens a gap that has already closed."
    },
    "prev_ch20_exercises_skeletal_interception_barriers": {
        "title": "Training a Growing Tree",
        "analogy": "While a tree is growing you can hold back a branch that runs ahead and stake one that lags. Headgear and chin cup are the restraining ties; myofunctional appliances and the face mask are the stakes that encourage growth. Muscle exercises keep the wind blowing evenly, and removing a barrier simply clears the paving stone lying over a shoot."
    },
    "space_ch21_methods_proximal_stripping": {
        "title": "Fitting One More Book on the Shelf",
        "analogy": "The shelf is full and one more book must go in. You can shave a little off the covers (stripping), widen the shelf (expansion), take a book out (extraction), push the end books back (distalization), straighten a leaning book (uprighting), turn a book that is sitting sideways (derotation) or let the front row stick out a little (proclination). Shaving gives only a couple of millimetres, so it suits only the smallest problem."
    },
    "space_ch21_molar_distalization": {
        "title": "Pushing a Cupboard Back With Your Feet Against the Wall",
        "analogy": "To push a heavy cupboard back you brace yourself against a wall, or you slide instead of the cupboard. The molar is the cupboard and the Nance button on the palate is the wall. Head gear braces outside the mouth, on the neck or skull, but only works while the patient is wearing it."
    },
    "space_ch22_rme_indications_effects": {
        "title": "Opening a Book Lying on Its Spine",
        "analogy": "The two halves of the palate are like the covers of a book joined at the back: push them apart and the gap is wide at the free edge and narrow at the hinge. That is why the split is widest between the incisors and towards the mouth. While the glue in the hinge is still soft the book opens easily; once it has set, a surgeon has to cut it."
    },
    "space_ch22_rme_appliances_activation": {
        "title": "A Car Jack Between Two Walls",
        "analogy": "The expansion screw is a small car jack set across the palate, and each quarter turn lifts it 0.18 mm. The appliances differ only in how the jack grips the walls: through acrylic pads and teeth, or through the teeth alone. Stop turning and remove the jack too soon, and the walls slide back, so it is locked in place for 3 to 6 months."
    },
    "space_ch22_slow_expansion": {
        "title": "Stretching New Shoes",
        "analogy": "A shoe stretched a little each evening keeps its new shape; one forced wide in a day springs back. Slow expansion is the nightly stretch: small force, many weeks, comfortable tissues and less relapse. The quad helix has four coils of extra wire, so like a longer spring it pushes gently over a longer distance."
    },
    "space_ch23_extraction_need_controversy": {
        "title": "Too Many Guests at the Table",
        "analogy": "Angle said every guest must stay, so make the table bigger. Case said a table stretched too far wobbles, so some guests must leave. Tweed counted the tables that stayed steady and found they were the ones with four chairs removed. Today the size of the table, the guests and how the room is still growing decide each case."
    },
    "space_ch23_choice_incisors_canines_premolars": {
        "title": "Tug of War Across the Gap",
        "analogy": "Take out the first premolar and the rope runs between six front teeth and a heavy back team of three: the front is pulled back. Take out the second premolar and the front team gains a member while the back team loses one: the back slides forward. Choose the gap according to which side you want to move."
    },
    "space_ch23_molars_balancing_compensating": {
        "title": "Keeping a See-saw and a Zip in Line",
        "analogy": "Remove a child from one side of a see-saw and it tilts, so you remove one from the other side as well: that is balancing, and the midline stays level. Upper and lower teeth also mesh like the two sides of a zip: lose a tooth from one side only and the zip no longer meets, so you remove one from the other side: that is compensating."
    },
    "appl_ch24_general_concepts": {
        "title": "Push the Trolley or Steer the River",
        "analogy": "A mechanical appliance is a hand pushing a trolley: its own spring or screw supplies the push. A myofunctional appliance is a gate placed in a river: it makes no force of its own, it only guides the current of the cheek, lip and tongue muscles where you want it. A passive retainer is the wheel stop that keeps the trolley parked."
    },
    "appl_ch25_action_components_clasps": {
        "title": "A Shirt Collar and Clothes Pegs",
        "analogy": "A tooth is widest at its contact point and narrow at the neck, like a head above a collar. A clasp grips the narrow collar and cannot slide off over the wide head. The Adams clasp puts one peg on each side of the neck, which holds far better than a string laid only across the front."
    },
    "appl_ch25_labial_bows": {
        "title": "Fishing Rods",
        "analogy": "A thick short rod pulls hard and hardly bends: that is the short labial bow, fit only for a small job. A thin long rod with a reel bends a long way and pulls gently for a long time: that is the Robert's retractor with its coil. When the front teeth have far to travel, choose the bendy rod."
    },
    "appl_ch25_springs_canine_retractors": {
        "title": "A Diving Board",
        "analogy": "A short thick diving board hardly moves and throws you hard; a long thin one dips far and pushes softly. Wire behaves the same way: twice as thick gives almost sixteen times the force, twice as long gives one eighth. A helix is a way of folding extra board into a small pool."
    },
    "appl_ch25_screws_baseplate_management": {
        "title": "The Chassis of a Car",
        "analogy": "The base plate is the chassis: engine (springs and screws) and seat belts (clasps) are useless until they are fixed to it. Make it too thick and nobody wants the car, too thin and it cracks. Bite planes are a jack placed under one end so that the wheels at the other end hang free and can move."
    },
    "appl_ch26_movements_banding_bonding": {
        "title": "Wallpaper and Hoops",
        "analogy": "Banding is a steel hoop hammered around a barrel: strong, but you must first make room between the barrels. Bonding is wallpaper on a wall: quick and neat, but only if the wall is roughened and dry first. Acid etching is the sandpaper that lets the paste grip."
    },
    "appl_ch26_passive_components": {
        "title": "Door Handles",
        "analogy": "A bracket is a door handle: it does no work itself, it only gives the hand (the arch wire) something to push. A rectangular key in a rectangular keyhole turns the door in every direction, which is the edgewise bracket; a round rod in a loose slot only lets the door swing, which is the ribbon arch bracket."
    },
    "appl_ch26_active_components": {
        "title": "The Bent Ruler",
        "analogy": "Bend a plastic ruler and it springs back pushing gently all the way: that is Nitinol. Bend a paper clip and it stays bent: that is formability, which lets you make loops. No wire is best at both, so the orthodontist changes wires as the job changes. Class II and Class III elastics are rubber bands named after the bite they correct."
    },
    "appl_ch26_techniques_stages": {
        "title": "From Hand Tailoring to Ready-made",
        "analogy": "Edgewise is a plain coat that the tailor must fold in three directions for every customer. Straight wire is a ready-made coat with the folds already sewn into the bracket. Begg first tips everyone roughly into line with a light push, then stands them upright at the end."
    },
    "appl_ch27_functional_general_principles": {
        "title": "Borrowed Muscle",
        "analogy": "A spring appliance carries its own engine. A functional appliance has none: like a sail, it only catches a force that is already there, the pull of the lips, cheeks, tongue and jaw muscles. It can pass that wind on to the teeth (force application) or shelter the teeth from it (force elimination)."
    },
    "appl_ch27_vestibular_screen_lip_bumper": {
        "title": "Raincoat and Car Bumper",
        "analogy": "The vestibular screen is a raincoat worn inside the lips: it keeps the lip and cheek pressure off the teeth, or presses only where it touches. The lip bumper is a car bumper: it stands in front of the lower teeth, takes the push of the lip, and passes that push back to the molars."
    },
    "appl_ch27_activator": {
        "title": "A Shoe That Only Fits One Way",
        "analogy": "The activator sits loosely until the lower jaw comes forwards, so the jaw keeps stepping into it. Stretched muscles then try to pull the jaw back and that pull does the work. Trimming the acrylic is like opening one side of a shoe: the teeth can move only where room is left."
    },
    "appl_ch27_activator_modifications": {
        "title": "One Car, Many Models",
        "analogy": "The basic activator is a plain car. Schwarz adds a springy joint, Wunderer adds a jack in front, Metzelder cuts the roof out for comfort, Karwetzky adds an adjustable hinge on each side, and Herren clamps the car to the garage and pushes the seat as far forward as it goes."
    },
    "appl_ch27_function_regulator_frankel": {
        "title": "Scaffolding Around a Wall",
        "analogy": "The Frankel appliance is scaffolding standing outside the wall. It hardly touches the teeth; it holds the cheeks and lips away so that the bone can grow outwards, and tugs gently on the surrounding skin of the bone. The small pad behind the lower incisors is a tap on the shoulder that reminds the jaw to stay forward."
    },
    "appl_ch27_bionator_twin_block": {
        "title": "Slim Frame and Sliding Wedges",
        "analogy": "The bionator is a slimmed down activator that is easier to live with. The twin block is two door wedges with matching slopes: each time the patient bites, the lower wedge slides forwards down the slope of the upper and takes the jaw with it."
    },
    "appl_ch27_herbst_jasper_jumper": {
        "title": "Door Closer and Bendy Straw",
        "analogy": "The Herbst is a metal door closer: a rod in a tube that holds the jaw forwards all day. The Jasper Jumper is a bendy straw that is slightly too long for its space: on biting it bows and pushes the upper teeth back and the lower teeth forward."
    },
    "appl_ch28_orthopaedic_force_head_gear": {
        "title": "Pushing a Cupboard by Its Handle",
        "analogy": "Push a drawer handle gently and only the drawer slides: that is orthodontic force on a tooth. Push the same handle hard and the drawer jams, so the whole cupboard moves: that is orthopaedic force on the jaw. Push at the middle of the cupboard and it slides straight; push at the top or bottom and it tips."
    },
    "appl_ch28_head_gear_types_uses": {
        "title": "Towing a Trailer",
        "analogy": "The upper jaw is a trailer and the strap is the tow rope. A rope from the neck pulls back and down, a rope from the back of the head pulls back and up, and two ropes together let you choose any direction in between."
    },
    "appl_ch28_face_mask": {
        "title": "Rowing Machine in Reverse",
        "analogy": "To pull the upper jaw forwards you must brace against something in front of it. The face mask braces on the forehead and chin, like feet against a wall, while elastics draw the upper jaw towards the frame."
    },
    "appl_ch28_chin_cup": {
        "title": "Hand on a Growing Branch",
        "analogy": "A chin cup is a steady hand that holds back a branch while it is still growing. Held from behind it slows forward growth; held from above it controls a face that is growing too long. It works only while there is growth and only if held for enough hours."
    },
    "corr_ch29_goals_incisor_relationship": {
        "title": "Planning a Journey",
        "analogy": "A treatment plan is a route map: first fix the destination (esthetics, function, stability), list the obstacles by importance, check the vehicle (is there growth left?), and remove the cause of the breakdown. Then re-check the map along the way."
    },
    "corr_ch29_space_extraction_anchorage_retention": {
        "title": "Balancing a Budget",
        "analogy": "Space is money. Add up every expense (crowding, rotations, curve of Spee, retraction, molar correction), allow for leakage (anchorage loss of almost 40%), and only then decide where the income comes from: stripping, expansion, distalization or extraction."
    },
    "corr_ch30_midline_diastema": {
        "title": "The Curtain That Will Not Stay Closed",
        "analogy": "Pulling two curtains together is easy; if something thick sits between them, or a breeze keeps blowing, they drift apart again. A diastema closes quickly, but it stays closed only if the frenum, habit or hidden tooth is dealt with and the curtains are pinned with a bonded retainer."
    },
    "corr_ch30_spacing_crowding_rotations": {
        "title": "Seats in a Row",
        "analogy": "Spacing is a bench with too few people, crowding a bench with too many: you either fill the gaps or make room first. A person sitting sideways (a rotated front tooth) takes less bench, so turning them to face forward needs more room; a broad person sitting sideways (a rotated molar) takes more, so turning them frees some."
    },
    "corr_ch31_class_ii_division_1": {
        "title": "The Drawer That Sticks Out",
        "analogy": "In Class II division 1 the upper drawer is pulled out too far or the lower one is pushed in too deep. While the cabinet is still being built (growth) you can adjust the rails; once it is finished you either rearrange the contents to hide the mismatch (camouflage) or rebuild the rails (surgery)."
    },
    "corr_ch31_class_ii_division_2": {
        "title": "A Door Shut Too Tight",
        "analogy": "In division 2 the upper front teeth have folded back like a door hiding the gap behind it, so the face looks fine but the lower jaw is trapped behind. Open the door first (procline the incisors), then bring the lower jaw forward."
    },
    "corr_ch32_class_iii_malocclusion": {
        "title": "The Lid Inside the Box",
        "analogy": "Normally the upper arch is a lid that fits over the lower box. In Class III the lid has slipped inside the box: it can no longer grow outward, and it pushes the box forward each time it closes. Free the lid early and both can grow properly."
    },
    "corr_ch33_open_bite": {
        "title": "The Gate That Will Not Meet",
        "analogy": "Two gate leaves that do not meet may have something wedged between them (a thumb or tongue) or hinges set at the wrong angle (skeletal rotation). Remove the wedge and light springs can bring the leaves together; if the hinges are wrong, pulling on the leaves is useless and the frame itself must be corrected."
    },
    "corr_ch34_crossbite_classification_etiology": {
        "title": "The Lid and the Box, Side to Side",
        "analogy": "The upper arch should overlap the lower all round, like a lid on a box. In crossbite one edge, or both edges, of the lid slip inside the box. The lid may be too small (skeletal), one corner may be bent (dental), or it may simply be put on crooked each time (functional)."
    },
    "corr_ch34_crossbite_management": {
        "title": "Freeing a Stuck Drawer",
        "analogy": "A single tooth in crossbite is a drawer caught behind its frame: a small lever (tongue blade) or a ramp (inclined plane) slips it over if there is room. If the whole cabinet is too narrow, you must widen the frame with an expander."
    },
    "corr_ch35_deep_bite": {
        "title": "The Curtain Hiding the Window",
        "analogy": "In a deep bite the upper front teeth are a curtain drawn too far down over the lower teeth. You can shorten the curtain (intrude the front teeth) or raise the curtain rail (let the back teeth erupt). Which one to choose depends on how much curtain shows when the patient smiles and on how much slack there is at rest."
    },
    "corr_ch36_cleft_embryology_classification": {
        "title": "Zips That Do Not Close",
        "analogy": "The face forms like several zips closing toward the midline. If one zip stops early a gap remains: in the lip, the gum ridge or the palate. The palatal zip also has to wait for the tongue to drop out of the way before its two sides can meet."
    },
    "corr_ch36_cleft_management": {
        "title": "A Relay Team",
        "analogy": "Cleft care is a relay from birth to adulthood. Each runner (surgeon, orthodontist, speech pathologist and others) must take the baton at the right time: feeding plate first, lip, palate, crossbite, then final alignment. The finishing line needs lifelong guarding because scar tissue keeps pulling."
    },
    "surg_ch37_minor_procedures": {
        "title": "Clearing the Road for the Tooth",
        "analogy": "Minor surgery is road work done for traffic. Extractions remove a parked car, exposure of a canine opens a blocked lane, frenectomy takes away a rope tied across the road, corticotomy loosens the surface so that traffic moves faster, and pericision cuts the elastic cord that would pull the car back."
    },
    "surg_ch37_orthognathic_surgery": {
        "title": "Moving the Shelf, Not the Books",
        "analogy": "When the shelves (jaws) are fixed at the wrong level, sliding the books (teeth) only hides the fault. First stand the books upright on their own shelf (decompensation), rehearse the move on a model (mock surgery), then cut and refix the shelf itself and tidy the books at the end."
    },
    "surg_ch38_retention_relapse": {
        "title": "The Stretched Rubber Band",
        "analogy": "A moved tooth is a peg pulled across a board with rubber bands still tied to it. Some bands (principal fibres) are retied in about four weeks, others (gingival fibres) may need forty. Let go of the peg too soon and it springs back; hold it until every band has been retied and it stays."
    },
    "surg_ch38_retainers": {
        "title": "The Plaster Cast After the Fracture",
        "analogy": "A retainer does no moving. Like a cast on a set bone, it only holds the position while the tissues heal around it. A removable retainer is a splint you can take off to wash; a bonded wire is a cast that stays on."
    },
    "misc_ch39_soldering_welding": {
        "title": "Glue Versus Clay",
        "analogy": "Soldering is gluing two sticks: the glue (filler) runs into the gap and sets, and the sticks never melt. Welding is pressing two pieces of soft clay together until they are one, with no glue at all. Flux is wiping the sticks clean so that the glue will hold."
    },
    "misc_ch39_study_models": {
        "title": "A Portrait in a Frame",
        "analogy": "The anatomic portion is the portrait and must not be altered. The artistic portion is the frame: it adds no information, but only a square, symmetrical frame shows at once whether the picture inside is crooked."
    },
    "misc_ch39_acrylization": {
        "title": "Icing a Cake",
        "analogy": "Salt and pepper is dusting sugar and dripping water on it, part by part, so the thickness is uneven and bubbles stay inside. Single mix is making the icing in a bowl first and spreading it. A thermoplastic sheet is ready-rolled icing laid over the cake."
    },
    "misc_ch40_basis_of_genetics": {
        "title": "The Recipe Library",
        "analogy": "Chromosomes are shelves, genes are recipes and DNA is the alphabet they are written in. Transcription is copying one recipe onto a card (messenger RNA); translation is cooking the dish (protein). A mutation is a spelling mistake in the recipe; a numerical disorder is a missing or an extra shelf."
    },
    "misc_ch40_genetics_in_orthodontics": {
        "title": "The Last Runner in Each Team",
        "analogy": "In Butler's theory every group of teeth is a relay team. The first runner (central incisor, first molar) follows the plan closely; the farther back in the team, the less exact the instructions, so the last members vary most. The first molar is an extra example, not in the source."
    },
    "misc_ch41_computers_applications": {
        "title": "The Clinic's Tireless Assistant",
        "analogy": "Think of an assistant who never tires. The keyboard is the ear, the CPU is the brain, RAM is the notepad in hand, the hard disk is the filing cabinet and the printer is the voice. The assistant follows instructions perfectly but has no judgement: the thinking stays with you."
    },
    "misc_ch41_computerized_cephalometrics": {
        "title": "Finding Points by Sound",
        "analogy": "A radiograph photographs the landmarks. The Digi Graph finds them the way you find a friend in the dark: the probe calls out from the skin, the microphones hear it and work out where the call came from."
    },
    "misc_ch42_adult_scope_diagnosis": {
        "title": "Renovating an Old House",
        "analogy": "Treating a child is like building a house: it is still growing and the plan can guide it. Treating an adult is like renovating: the walls are fixed, there are old repairs everywhere, and you check the foundations (the periodontium) before you move anything."
    },
    "misc_ch42_adult_treatment": {
        "title": "A Post in Shallow Soil",
        "analogy": "Push the top of a post set deep in soil and it hardly tips. Wash away half the soil and the same push tips it easily, because the pivot is now further down. Bone loss does this to a tooth, so push more gently and control the tipping."
    },
    "intro_ch01_definition_aims_scope": {
        "title": "The Three-Legged Stool",
        "analogy": "Jackson's triad is a stool with three legs: function, structure and looks. A stool with one short leg may look fine in the shop but tips over in use, just as a beautiful result without muscle balance relapses."
    },
    "intro_ch01_history_of_orthodontics": {
        "title": "The Crowded Bus",
        "analogy": "Angle met a crowded bus by making the bus bigger (arch expansion); Case asked a few passengers to get down (extraction). The argument over which is right shaped the whole speciality."
    },
    "growth_ch02_definitions_factors_concepts": {
        "title": "Four Shops on One Street",
        "analogy": "Scammon's tissues are four shops: the clinic (lymphoid) overstaffs during the epidemic of childhood and later lays people off; the school (neural) is built first and finished early; the grocery (general) grows in two bursts; the wedding hall (genital) stays shut until puberty."
    },
    "growth_ch02_methods_of_studying_growth": {
        "title": "Following One Child or Photographing the Whole School",
        "analogy": "A longitudinal study photographs one child every birthday; a cross-sectional study photographs the whole school on one day. The first shows how that child grew, the second is quick but mixes different children."
    },
    "growth_ch02_bone_growth_osteogenesis": {
        "title": "Moving a Wall or Moving the House",
        "analogy": "Cortical drift is bricks added on one side of a wall and removed from the other, so the wall creeps along. Displacement is the whole house being pushed: by its own extension (primary) or by the neighbour's extension (secondary)."
    },
    "growth_ch02_theories_of_growth": {
        "title": "Balloon Inside a Jacket",
        "analogy": "In Moss' view the skull is the jacket and the brain is the balloon. The jacket does not decide to grow; it is carried outward as the balloon expands (capsular matrix), while its pockets are pulled into shape by whatever tugs on them (periosteal matrix)."
    },
    "growth_ch03_cranial_base": {
        "title": "The Zipper Under the Brain",
        "analogy": "The spheno-occipital synchondrosis works like a loading dock between two railway wagons: planks are added on both sides of the dock, so the wagons move apart and each also becomes longer. Under the heavy brain only cartilage can keep working, because it tolerates pressure."
    },
    "growth_ch03_prenatal_maxilla_palate": {
        "title": "Two Garage Doors and a Parked Car",
        "analogy": "The palatal shelves are two garage doors hanging down beside a parked car, the tongue. When the car drives out as the jaw opens a little, the doors swing up to the horizontal within hours and lock together."
    },
    "growth_ch03_prenatal_mandible": {
        "title": "Scaffolding Beside a Wall",
        "analogy": "Meckel's cartilage is scaffolding: the mandible is built alongside it, on its outer side, and most of the scaffold is then removed. The few pieces kept are used elsewhere, such as the malleus and incus."
    },
    "growth_ch03_postnatal_maxilla": {
        "title": "A Drawer Pulled Out",
        "analogy": "The parallel sutures are like the runners of a drawer. The soft tissue pulls the drawer (maxilla) downward and forward, a gap opens along the runners and new bone fills it."
    },
    "growth_ch03_postnatal_mandible": {
        "title": "The Escalator and the Follower",
        "analogy": "Old view: the condyle pushes the mandible like a jack against the skull base. Present view: the soft tissues carry the mandible away and the condyle grows after it, like a person walking to keep hold of a moving handrail."
    },
    "growth_ch04_tooth_development_gum_pads": {
        "title": "Making a Bell on a String",
        "analogy": "The enamel organ hangs from the dental lamina like a clapperless bell on a string: first a knob (bud), then a dented knob (cap), then a proper bell. Whatever fills the bell (papilla) becomes dentin and pulp; the wrapping around it (sac) becomes cementum and ligament."
    },
    "growth_ch04_deciduous_permanent_chronology": {
        "title": "Seats Reserved for Bigger Guests",
        "analogy": "The gaps between milk teeth are empty seats kept for larger guests. If the row is already packed with small children, the adults who arrive later must squeeze in crookedly."
    },
    "growth_ch04_mixed_dentition": {
        "title": "Loose Change After Shopping",
        "analogy": "Leeway space is loose change: the larger deciduous canine and molars are sold, the smaller premolars and canine are bought, and the few millimetres left over are spent by the lower molar to walk forward into Class I."
    },
    "growth_ch05_oral_functions": {
        "title": "Learning to Pour Without Spilling",
        "analogy": "The infant swallows with the mouth open and the tongue acting as a cork between the gum pads. Once teeth arrive, the doors (teeth) close first and the tongue does its work indoors, behind them."
    },
    "growth_ch05_buccinator_trajectories": {
        "title": "A Tent Between Two Winds",
        "analogy": "The teeth stand like a tent wall with wind on both sides: the buccinator band pushes in, the tongue pushes out. The tent stays where the two winds balance. The buttresses are its poles, placed exactly where the load falls."
    },
    "occ_ch08_classification_heredity": {
        "title": "Weather versus a Leaking Tap",
        "analogy": "General factors are the weather: they affect the whole house (body). Local factors are a leaking tap: only the nearby floor (adjacent and opposing teeth) is spoiled. Graber's list simply asks whether to blame the sky or the tap."
    },
    "occ_ch08_general_factors": {
        "title": "A Clock Running Slow or Fast",
        "analogy": "The thyroid sets the clock of the dentition. Too little hormone and every tooth is late, with milk teeth overstaying; too much and every tooth is early, but the bone underneath is thin."
    },
    "occ_ch08_local_factors": {
        "title": "Seats in a Full Bus",
        "analogy": "Teeth behave like passengers. An extra passenger (supernumerary) crowds everyone, an empty seat (early loss) is quickly taken by the neighbour, and someone who refuses to get down (retained tooth) forces the next one to stand in the aisle."
    },
    "occ_ch09_thumb_sucking": {
        "title": "A Doorstop Between the Teeth",
        "analogy": "The thumb is a doorstop: it holds the front door open (open bite), pushes the upper panel out and the lower panel in. How badly the door warps depends on how long, how often and how hard the stop is wedged: the trident."
    },
    "occ_ch09_tongue_thrust": {
        "title": "Closing a Gap With Your Shoulder",
        "analogy": "In the simple type the tongue leans into one gap to seal the lips while the back teeth stay shut. In the complex type the whole gate is open, so there is no fixed gap to blame and the occlusion is unreliable."
    },
    "occ_ch09_mouth_breathing": {
        "title": "A Tent Without Its Pole",
        "analogy": "The tongue is the pole that holds the upper arch from inside. When it drops to let air in through the mouth, the cheeks (tent walls) press inwards and the arch narrows."
    },
    "occ_ch09_bruxism_lip_nail_biting": {
        "title": "Grinding a Pestle With No Spice",
        "analogy": "Bruxism is a pestle worked in an empty mortar: no food, only wear of the stone. A night guard is the cloth laid in between."
    },
    "occ_ch10_prevalence_hld_tpi": {
        "title": "A Triage Desk",
        "analogy": "An index is a triage desk: it does not name the disease, it decides who is seen first. The HLD index asks only if the handicap has crossed the line of 13; the TPI sorts people into low, middle and high priority queues."
    },
    "occ_ch10_summary_of_indices": {
        "title": "Rulers That Grew Longer",
        "analogy": "The first index only counted crooked teeth. The next added a ruler (1.5 mm) and a protractor (45 degrees). Later ones added weights and grouped the findings into syndromes, until the last also looked at the patient's face and function."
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
    "dx_ch11_diagnostic_aids_case_history": [
        {"q": "Define orthodontic diagnosis (OAS).", "a": "It deals with recognition of the various characteristics of the malocclusion; it involves collection of pertinent data in a systematic manner to help in identifying the nature and cause of the problem (p133)."},
        {"q": "Radiographs among the essential aids?", "a": "Periapical, bite wing and panoramic (p133)."},
        {"q": "Why record sex?", "a": "Females usually precede males in onset of growth spurts, puberty and termination of growth (p134)."},
        {"q": "Significance of forceps delivery?", "a": "TMJ injury that can manifest as marked mandibular growth retardation (p138)."},
        {"q": "Sheldon's body types?", "a": "Ectomorphic (tall, thin), mesomorphic (average), endomorphic (short, obese) (p139)."}
    ],
    "dx_ch11_extraoral_intraoral_examination": [
        {"q": "Two lines used for facial profile?", "a": "Forehead to soft tissue point A; point A to soft tissue pogonion (p140)."},
        {"q": "Finger test result in skeletal Class II?", "a": "Index finger anterior to middle finger; hand points upwards (p142)."},
        {"q": "FH and mandibular plane meet beyond the occiput?", "a": "Low angle case, horizontal growing face (p142)."},
        {"q": "Normal nasolabial angle?", "a": "110 degrees (p144)."},
        {"q": "Which ruga is in line with the canines?", "a": "The third rugae (p145)."}
    ],
    "dx_ch11_functional_examination": [
        {"q": "Normal freeway space?", "a": "3 mm in the canine region (p146)."},
        {"q": "Three methods to record rest position?", "a": "Phonetic, command and non-command (p146)."},
        {"q": "Path of closure in Class II div 2?", "a": "Backward, from premature incisor contact (p147)."},
        {"q": "Normal maximum inter-incisal opening?", "a": "40-45 mm (p147)."},
        {"q": "Signs of persisting infantile swallow?", "a": "Tongue tip protrusion, perioral muscle contraction, no molar contact during swallowing (p148)."}
    ],
    "dx_ch11_records_models_radiographs": [
        {"q": "Gnathostatic models?", "a": "Study models with the maxillary base trimmed to the Frankfort horizontal plane (p148)."},
        {"q": "Diagnostic set-up: who and how?", "a": "H.D. Kesling; fretsaw, horizontal cut 3 mm apical to gingival margin, reset in red wax (p148, p150)."},
        {"q": "Resting potential of muscle fibre?", "a": "85-90 mV, negative inside (p151)."},
        {"q": "Preferred periapical technique and why?", "a": "Paralleling (right angle, long cone); reduces geometric distortion (p152)."},
        {"q": "What does a panoramic film fail to show?", "a": "Inclination of anterior teeth (p155)."}
    ],
    "dx_ch11_recent_advances_diagnostic_aids": [
        {"q": "Xeroradiography inventor and year?", "a": "Chester F. Carlson, 1937 (p156)."},
        {"q": "Digi Graph principle?", "a": "Video imaging, computer technology and sonic digitizing; landmarks as X, Y, Z co-ordinates without radiation (p156-157)."},
        {"q": "Two contraindications or limits of MRI?", "a": "Cardiac pacemaker; useless in bony lesions (p157)."},
        {"q": "What does subtraction radiography remove?", "a": "Structured noise - all anatomic structures that have not changed between examinations (p159)."},
        {"q": "Photocephalometry?", "a": "Thomas 1978; three radio-opaque markers; photographs superimposed on cephalometric tracings (p160)."}
    ],
    "dx_ch12_cephalometrics_intro_errors": [
        {"q": "Define cephalometrics (OAS).", "a": "The term used to describe the analysis and measurements made on the cephalometric radiographs (p161)."},
        {"q": "Who introduced the cephalostat, and when?", "a": "Broadbent (U.S.A.) and Hofrath (Germany), simultaneously, 1931 (p161)."},
        {"q": "Source to mid-sagittal plane distance?", "a": "5 feet (152.4 cm) (p163)."},
        {"q": "Orbital pointer contacts?", "a": "The lower border of the left orbit - vertical stabilization (p162-163)."},
        {"q": "Minimize magnification error?", "a": "Long focus-object, short object-film distance; angular rather than linear measurements (p177)."}
    ],
    "dx_ch12_landmarks_planes": [
        {"q": "Requirements of a landmark?", "a": "Easily seen; uniform in outline and reproducible; permits valid measurement of lines and angles (p163, p165)."},
        {"q": "Point A and B synonyms?", "a": "Subspinale and supramentale (p165)."},
        {"q": "Define gnathion.", "a": "Most antero-inferior point on the symphysis; constructed by a perpendicular to the Me-Pog line (p166)."},
        {"q": "Three mandibular planes?", "a": "Tangent to lower border (Tweed); Go-Gn (Steiner); Go-Me (Downs) (p167)."},
        {"q": "What does SN represent?", "a": "The anterior cranial base (p166)."}
    ],
    "dx_ch12_downs_analysis": [
        {"q": "Downs sample?", "a": "20 Caucasians, 12-17 years, both sexes; 5 skeletal + 5 dental parameters (p169)."},
        {"q": "Facial angle norm and meaning?", "a": "87.8 deg (82-95); mandible to upper face; up in Class III, down in Class II (p169)."},
        {"q": "A-B plane angle norm?", "a": "-4.6 deg (-9 to 0); positive may be found in Class II (p169)."},
        {"q": "Y axis norm?", "a": "59 deg in text, 59.4 deg in Table 1 (53-66); larger = vertical growth (p169, p172)."},
        {"q": "Inter-incisal angle (Downs)?", "a": "135.4 deg (130-150.5); increased in Class II div 2 (p169)."}
    ],
    "dx_ch12_steiner_tweed_wits": [
        {"q": "SNA, SNB, ANB norms?", "a": "82, 80 and 2 degrees (p172)."},
        {"q": "Steiner dental norms?", "a": "U1-NA 22 deg / 4 mm; L1-NB 25 deg / 4 mm; inter-incisal 131 deg (p175)."},
        {"q": "Steiner S line?", "a": "Soft tissue chin to the middle of the 'S' of the lower border of the nose; lips should touch it (p175)."},
        {"q": "Tweed norms?", "a": "FMPA 25 (16-35), IMPA 90 (85-95), FMIA 65 (60-75) deg (p176)."},
        {"q": "Wits norm?", "a": "Males BO 1 mm ahead of AO; females coincide; Class II positive, Class III negative (p178)."}
    ],
    "dx_ch13_maturity_hand_wrist_anatomy": [
        {"q": "Basis of skeletal age assessment?", "a": "Ossification centres appear and mature at different times in a predictable sequence (p179)."},
        {"q": "Carpal rows?", "a": "Proximal: scaphoid, lunate, triquetral, pisiform; distal: trapezium, trapezoid, capitate, hamate (p180)."},
        {"q": "Three phalangeal stages?", "a": "Epiphysis equals diaphysis; epiphysis caps diaphysis; fusion (p180)."},
        {"q": "Hand-wrist film before orthognathic surgery?", "a": "When surgery is undertaken between 16-20 years, to assess growth status (p182)."},
        {"q": "Sesamoid bone?", "a": "Small nodular bone embedded in tendons in the region of the thumb (p182)."}
    ],
    "dx_ch13_hand_wrist_methods": [
        {"q": "Bjork stage 4?", "a": "Ulnar sesamoid mineralization and increased hamular ossification; beginning of the pubertal spurt (p182)."},
        {"q": "Bjork stage 5?", "a": "Capping in MP3, thumb proximal phalanx and radius; heralds the peak (p185)."},
        {"q": "Bjork stage 9?", "a": "Radius fusion; end of skeletal growth; 18.5 y males, 16.0 y females (p185)."},
        {"q": "Fishman: year, number, sites?", "a": "1982; 11 SMIs; thumb, third finger, fifth finger, radius (p186)."},
        {"q": "Hagg and Taranger sites?", "a": "Ulnar sesamoid (S), MP3, DP3 and radius (R) on annual films 6-18 years (p186)."}
    ],
    "dx_ch13_cervical_vertebrae_tooth_mineralization": [
        {"q": "Who described cervical vertebrae maturation?", "a": "Hassel and Farman (p189)."},
        {"q": "Six stages?", "a": "Initiation, acceleration, transition, deceleration, maturation, completion (p189-191)."},
        {"q": "Growth expected at transition?", "a": "25% to 65%, acceleration towards peak height velocity (p189)."},
        {"q": "Order in which concavities appear?", "a": "C2, then C3, then C4 (p189)."},
        {"q": "Tooth used by Chertkow?", "a": "Lower canine (p192)."}
    ],
    "dx_ch14_carey_ashley_howe": [
        {"q": "Carey's analysis: which cast and what is measured?", "a": "Lower cast; arch length (brass wire, mesial of 6 to mesial of 6) versus tooth material 5 to 5 (p193)."},
        {"q": "Carey inference?", "a": "0-2.5 mm proximal stripping; 2.5-5 mm extract second premolars; more than 5 mm extract first premolars (p194)."},
        {"q": "PMBAW measuring point if canine fossa unclear?", "a": "8 mm below the crest of the inter-dental papilla distal to the canine (p195)."},
        {"q": "PMBAW % formula?", "a": "PMBAW x 100 / TTM (p195)."},
        {"q": "PMBAW % inference?", "a": "37 or less extraction; 44 or more non-extraction; 37-44 borderline (p195)."}
    ],
    "dx_ch14_pont_linder_harth_korkhaus": [
        {"q": "Pont's CPV and CMV?", "a": "SI x 100 / 80 and SI x 100 / 64 (p196)."},
        {"q": "MPV and MMV landmarks?", "a": "Distal pits of first premolars; mesial pits of first molars (p196)."},
        {"q": "When is expansion needed?", "a": "Measured value less than calculated value (p196)."},
        {"q": "Linder Harth CPV?", "a": "SI x 100 / 85 (p196)."},
        {"q": "Korkhaus: increased incisor distance?", "a": "Proclined upper anteriors (p196)."}
    ],
    "dx_ch14_bolton_mixed_dentition": [
        {"q": "Bolton overall ratio and norm?", "a": "Md 12 x 100 / Mx 12 = 91.3% (p197)."},
        {"q": "Bolton anterior ratio and norm?", "a": "Md 6 x 100 / Mx 6 = 77.2% (p197)."},
        {"q": "Moyers predicts what from what?", "a": "Combined width of 3, 4, 5 from the sum of four lower permanent incisors (p197)."},
        {"q": "Reliable probability level?", "a": "75% (p198)."},
        {"q": "Radiographic formula?", "a": "Y1 = X1 x Y2 / X2 (p198)."}
    ],
    "biomech_ch15_physiologic_histology_tooth_movement": [
        {"q": "Rule of thumb of tooth movement?", "a": "Bone under pressure resorbs; bone under tension forms (p199)."},
        {"q": "Theories of eruption?", "a": "Blood pressure, root growth (not accepted), hammock ligament (Sicher), PDL traction (p200)."},
        {"q": "PDL compression with mild force?", "a": "To almost 1/3rd of original thickness (p201)."},
        {"q": "Frontal resorption?", "a": "Resorption in the alveolar plate immediately adjacent to the ligament with physiologic forces (p201)."},
        {"q": "Secondary remodeling for labial movement?", "a": "Deposition on outer labial plate, resorption on lingual side of lingual plate (p201-203)."}
    ],
    "biomech_ch15_optimum_force_hyalinization_phases": [
        {"q": "Optimum force value?", "a": "Capillary pulse pressure, 20-26 gm/sq. cm of root surface (Oppenheim and Schwarz, p204)."},
        {"q": "Define hyalinization.", "a": "Tissue degeneration with formation of a clear, eosinophilic homogenous substance (p204)."},
        {"q": "Osteoclasts appear in marrow spaces after?", "a": "20-30 hours (p204)."},
        {"q": "Hyalinization site in bodily movement?", "a": "Middle portion of the root (p205)."},
        {"q": "Burstone's three phases with numbers?", "a": "Initial 0.4-0.9 mm in a week; lag 2-3 weeks (up to 10); post lag (p205-206)."}
    ],
    "biomech_ch15_theories_tooth_movement": [
        {"q": "Three accepted theories?", "a": "Pressure tension (Schwarz), blood flow (Bien), bone bending piezoelectric (p206)."},
        {"q": "Squeeze film effect?", "a": "Sustained force squeezes PDL fluid to apex and cervical margins, decreasing movement (Bien, p207)."},
        {"q": "Who first noted bone bending?", "a": "Farrar, 1876 (p207)."},
        {"q": "Sources of piezoelectricity?", "a": "Collagen, hydroxyapatite, their interface, ground substance mucopolysaccharide (p207-208)."},
        {"q": "Concavity charge and response?", "a": "Negative; bone deposition (p208)."}
    ],
    "biomech_ch15_bone_deposition_resorption_biochemistry": [
        {"q": "Osteoblast histogenesis?", "a": "Paravascular precursor, committed osteoprogenitor, G1 then G2 preosteoblast, osteoblast (p208)."},
        {"q": "Three stages of new bone?", "a": "Osteoid, bundle bone, lamellated bone (p208)."},
        {"q": "Matrix-degrading enzyme?", "a": "Cathepsin B-1 (p210)."},
        {"q": "Second messengers?", "a": "Cyclic AMP, cyclic GMP, calcium (p210)."},
        {"q": "Alternative pathway?", "a": "Tissue injury releases hydrolytic enzymes activating collagenase (p210, p212)."}
    ],
    "biomech_ch16_force_couple_resistance_moment": [
        {"q": "Define couple and its effect.", "a": "Two equal, opposite, parallel non-collinear forces; pure rotation (p214)."},
        {"q": "Centre of resistance of a single-rooted tooth?", "a": "Between one third and one half of the root, apical to the alveolar crest (p214)."},
        {"q": "Centre of resistance of a multi-rooted tooth?", "a": "Between the roots, 1-2 mm apical to the furcation (p214)."},
        {"q": "Moment formula and unit?", "a": "Force x perpendicular distance from centre of resistance; gram millimetres (p215)."},
        {"q": "Centre of rotation in translation?", "a": "At infinity (p216)."}
    ],
    "biomech_ch16_types_tooth_movement_force": [
        {"q": "Controlled versus uncontrolled tipping?", "a": "Centre of rotation at apex versus apical to and very close to the centre of resistance (p217)."},
        {"q": "Define torquing.", "a": "Reverse tipping with lingual movement of the root (p217)."},
        {"q": "Two types of pure rotation?", "a": "Transverse (long axis changes) and long-axis (angulation unchanged) (p217)."},
        {"q": "Intermittent force example and activation?", "a": "Removable active plates; activation twice the expected soft-tissue deformation (p219-220)."},
        {"q": "Interrupted force pattern?", "a": "200-300 gms for 10-14 hours a day, e.g. night-time extra-oral appliance (p220)."}
    ],
    "biomech_ch17_anchorage_sources_classification": [
        {"q": "Graber's definition of anchorage?", "a": "The nature and degree of resistance to displacement offered by an anatomic unit for the purpose of effecting tooth movement (p221)."},
        {"q": "Intra-oral sources?", "a": "Teeth, alveolar bone, basal jaw bone, musculature (p221)."},
        {"q": "Root form with maximum resistance?", "a": "Triangular - canines and maxillary incisors (p222)."},
        {"q": "Extra-oral sources?", "a": "Cranium, back of the neck, facial bones (p222)."},
        {"q": "Bases of Moyers' classification?", "a": "Manner of force application, jaws involved, site, number of units (p223)."}
    ],
    "biomech_ch17_types_reinforcement_planning": [
        {"q": "Simple anchorage root area rule?", "a": "Anchor unit root area double that of teeth moved (p223)."},
        {"q": "Examples of reciprocal anchorage?", "a": "Midline diastema closure, crossbite elastics, arch expansion (p224)."},
        {"q": "Baker's anchorage?", "a": "Intermaxillary anchorage, e.g. Class II and Class III elastics (p225)."},
        {"q": "Sved appliance?", "a": "Upper anterior inclined plane with incisal capping, reinforces maxillary anchorage (p226)."},
        {"q": "Maximum, moderate, minimum anchorage?", "a": "Not more than 1/4, 1/4 to 1/2, more than 1/2 of extraction space lost (p228)."}
    ],
    "biomech_ch18_age_factor": [
        {"q": "Transient malocclusions?", "a": "Gum pad open bite, deciduous spacing, first deep bite, flush terminal plane, ugly duckling stage, second deep bite (p229)."},
        {"q": "Dental age is judged by?", "a": "Stage of calcification and root development (p230)."},
        {"q": "Benefits of early treatment?", "a": "Growth modification, prevention and interception, natural growth forces, less psychological distress (p230)."},
        {"q": "Adult apical foramen risk?", "a": "Narrow: non-vitality, root resorption, ankylosis (p231)."},
        {"q": "Periodontally involved teeth?", "a": "Move more readily, offer poor anchorage (p231)."}
    ],
    "prev_ch19_preventive_procedures": [
        {"q": "Preventive versus interceptive?", "a": "In anticipation of a problem versus after it has manifested (p233)."},
        {"q": "Permissible quadrant difference in shedding?", "a": "Not more than 3 months (p236)."},
        {"q": "Management of ankylosed deciduous teeth?", "a": "Surgical removal at an appropriate time (p237)."},
        {"q": "Milwaukee brace?", "a": "Corrects scoliosis; retards mandibular growth; protect with functional appliances or soft positioners (p237)."},
        {"q": "Deeply locked first permanent molar?", "a": "Slice the distal surface of the second deciduous molar (p237)."}
    ],
    "prev_ch19_space_maintainers_classification_removable": [
        {"q": "Space maintainer?", "a": "A device used to maintain the space created by the loss of a deciduous tooth (p238)."},
        {"q": "Three authors of space maintainer classifications?", "a": "Hitchcock, Raymond C. Thurow, Hinrichsen (p238)."},
        {"q": "Hinrichsen Class II?", "a": "Cantilever type: distal shoe, band and loop (p238)."},
        {"q": "Contraindications of removable maintainers?", "a": "Poor co-operation, acrylic allergy, uncontrolled epilepsy (p239)."},
        {"q": "Early loss of deciduous second molar?", "a": "Mesial migration of 6; second premolar impacted or deflected (p238)."}
    ],
    "prev_ch19_fixed_space_maintainers_planning": [
        {"q": "Band and loop indication?", "a": "Unilateral, posterior, single tooth lost (p241)."},
        {"q": "Most effective lower arch maintainer?", "a": "Lingual arch (p241)."},
        {"q": "Palatal arch wire?", "a": "0.036 inch hard stainless steel (p242)."},
        {"q": "Maximum space loss?", "a": "Within 6 months of extraction (p243)."},
        {"q": "Root formed at eruption, and bone rate?", "a": "3/4th of root; premolars 4-5 months per 1 mm of bone (p243)."}
    ],
    "prev_ch20_interceptive_serial_extraction": [
        {"q": "Who coined serial extraction?", "a": "Kjellgren, 1929 (p246)."},
        {"q": "Minimum arch length deficiency?", "a": "Not less than 5 - 7 mm (p247)."},
        {"q": "Dewel's sequence?", "a": "C at 8-9 years, D a year later, then erupting 4 (p249)."},
        {"q": "Tweed's sequence?", "a": "D around 8 years, then 4 and C simultaneously (p249-251)."},
        {"q": "Ditching?", "a": "Space between the canine and second premolar (p247)."}
    ],
    "prev_ch20_crossbite_habits_space_regaining": [
        {"q": "Best time to treat a crossbite?", "a": "The first time it is seen (p251)."},
        {"q": "Functional anterior crossbite?", "a": "Pseudo Class III; eliminate occlusal prematurities (p251)."},
        {"q": "Thumb sucking normal until?", "a": "2 1/2 - 3 years (p252)."},
        {"q": "Habitual mouth breathing?", "a": "Vestibular screen (p252)."},
        {"q": "Gerber space regainer?", "a": "U tube on banded molar, U rod, open coil springs (p254)."}
    ],
    "prev_ch20_exercises_skeletal_interception_barriers": [
        {"q": "Elastic in tongue exercises?", "a": "5/16 inch (p254)."},
        {"q": "Button pull button size?", "a": "1 1/2 inch diameter (p254)."},
        {"q": "Class II, mandibular retrognathism?", "a": "Myofunctional appliance (p255)."},
        {"q": "Class III, maxillary retrognathism?", "a": "Myofunctional appliance (FR III) and face mask (p255)."},
        {"q": "Dressing after surgical exposure?", "a": "Cement dressing for 2 weeks (p256)."}
    ],
    "space_ch21_methods_proximal_stripping": [
        {"q": "Seven methods of gaining space?", "a": "Stripping, expansion, extraction, distalization, uprighting, derotation, proclination (p257)."},
        {"q": "Synonyms of proximal stripping?", "a": "Reproximation, slenderization, disking, proximal slicing (p257)."},
        {"q": "Space range for stripping?", "a": "0 - 2.5 mm (p257)."},
        {"q": "Enamel limit?", "a": "Not more than 50% of its thickness (p258)."},
        {"q": "Contra-indications?", "a": "Young patients (large pulp) and caries susceptible patients (p258)."}
    ],
    "space_ch21_molar_distalization": [
        {"q": "Best timing for distalization?", "a": "Mixed dentition, before the second permanent molar erupts (p261)."},
        {"q": "Main indication?", "a": "Mild to moderate Class II molar relation with a normal mandible (p261)."},
        {"q": "Sagittal appliance?", "a": "Split acrylic plate with a jack screw, one tooth at a time (p261-262)."},
        {"q": "Jones jig?", "a": "Open coil spring with a Nance button (p263)."},
        {"q": "Pendulum activation?", "a": "Open the helix and engage the ends in the palatal sleeves (p263)."}
    ],
    "space_ch22_rme_indications_effects": [
        {"q": "Father of R.M.E.?", "a": "Emerson C. Angell, 1860 (p265)."},
        {"q": "Melsen on suture growth?", "a": "Up to 16 years in girls, 18 years in boys (p266)."},
        {"q": "Shape of opening?", "a": "Fan-shaped or triangular, widest at the incisors and oral side (p267)."},
        {"q": "Reliable clinical sign of separation?", "a": "Midline diastema, about half the screw opening (p268)."},
        {"q": "Nasal effect?", "a": "Air flow resistance reduced by 45 - 60% (p268)."}
    ],
    "space_ch22_rme_appliances_activation": [
        {"q": "Tooth borne expanders?", "a": "Isaacson and Hyrax (p269)."},
        {"q": "Tooth and tissue borne expanders?", "a": "Derichsweiler and Hass (p269)."},
        {"q": "One turn of the screw?", "a": "90 degrees = 0.18 mm (p272)."},
        {"q": "Timms' schedule?", "a": "Up to 15 years 90 degrees twice a day; over 15 years 45 degrees 4 times a day (p272)."},
        {"q": "Retention?", "a": "Not less than 3 - 6 months (p273)."}
    ],
    "space_ch22_slow_expansion": [
        {"q": "Slow expansion rate and force?", "a": "0.5-1 mm per week; 2-4 pounds (p274)."},
        {"q": "Rapid expansion force and time?", "a": "10-20 pounds; 1-2 weeks (p274)."},
        {"q": "Coffin spring wire?", "a": "Omega shaped, 1.25 mm (p274)."},
        {"q": "Quad helix wire?", "a": "0.038 inch, soldered to first molar bands (p275)."},
        {"q": "Parts of the quad helix?", "a": "Two anterior and two posterior helices, anterior bridge, palatal bridges, outer arms (p275)."}
    ],
    "space_ch23_extraction_need_controversy": [
        {"q": "Angle versus Case?", "a": "Angle non-extraction with arch expansion; Case extraction for esthetics and stability (p277)."},
        {"q": "Who reintroduced extraction?", "a": "Charles Tweed, late 1940's; four first premolars (p277)."},
        {"q": "Extraction in Class I?", "a": "Both arches (p278)."},
        {"q": "Extraction in Class II?", "a": "Upper arch; both if lower crowding or molars not in full Class II (p278)."},
        {"q": "Extraction in Class III?", "a": "Lower arch or both; upper alone avoided (p279)."}
    ],
    "space_ch23_choice_incisors_canines_premolars": [
        {"q": "First premolar indications?", "a": "Moderate to severe anterior crowding or proclination (p283)."},
        {"q": "Second premolar and anchorage?", "a": "When 4-5 mm of anchorage loss is deliberately desired (p284)."},
        {"q": "Lower incisor extraction effects?", "a": "Narrow inter-canine width, retroclination, deep bite, crowding returns (p280)."},
        {"q": "Canine extraction effect?", "a": "Flattening of face, altered expression, poor contact (p282)."},
        {"q": "Premolar for open bite?", "a": "Second premolar: the bite deepens (p284)."}
    ],
    "space_ch23_molars_balancing_compensating": [
        {"q": "Balancing extraction?", "a": "Another tooth on the opposite side of the same arch (p286)."},
        {"q": "Compensating extraction?", "a": "Teeth in opposite jaws, preserving buccal occlusion (p286)."},
        {"q": "Wilkinson extraction?", "a": "Four first permanent molars at 8 1/2 - 9 1/2 years (p285)."},
        {"q": "Second molar extraction, third molar tilt?", "a": "Upright or not more than 30 degrees mesially (p286)."},
        {"q": "Driftodontics?", "a": "Spontaneous decrowding by drifting of teeth (p287)."}
    ],
    "appl_ch24_general_concepts": [
        {"q": "Define orthodontic appliance.", "a": "A device by means of which mild pressure may be applied to teeth and supporting structures to bring about bone changes which allow tooth movement (p289)."},
        {"q": "Two broad groups?", "a": "Mechanical and myofunctional; each removable or fixed (p289)."},
        {"q": "Major limitation of removable appliances?", "a": "Only tipping movements (p290)."},
        {"q": "Most important disadvantage of fixed appliances?", "a": "Oral hygiene maintenance (p292)."},
        {"q": "Four headings of ideal requirements?", "a": "Biologic, mechanical, esthetic, hygienic (p293)."}
    ],
    "appl_ch25_action_components_clasps": [
        {"q": "How do removable appliances move teeth?", "a": "Single force on the crown: tipping around the centre of resistance (p296)."},
        {"q": "Adams clasp wire and bridge angle?", "a": "0.7 mm hard round stainless steel; 45 degrees to the long axis (p298)."},
        {"q": "Synonyms of the Adams clasp?", "a": "Liverpool, universal, modified arrowhead (p298)."},
        {"q": "Jackson's clasp?", "a": "1906; full or U clasp (p298)."},
        {"q": "Clasps using proximal undercuts?", "a": "Adams and Crozat (p297)."}
    ],
    "appl_ch25_labial_bows": [
        {"q": "Short labial bow gauge and activation?", "a": "0.7 mm; 1 mm palatal displacement (p304)."},
        {"q": "Robert's retractor?", "a": "0.5 mm wire, 3 mm coil mesial to canine, in tubing; overjet over 4 mm (p305-306)."},
        {"q": "Apron spring gauge and activation?", "a": "0.4 mm; up to 3 mm (p307)."},
        {"q": "Bow used only as a retainer?", "a": "Fitted labial bow (p307)."},
        {"q": "Reverse labial bow activation?", "a": "Open the U loop, then a compensatory bend at its base (p305)."}
    ],
    "appl_ch25_springs_canine_retractors": [
        {"q": "Force formula?", "a": "F = D4 / L3 (p307)."},
        {"q": "Double the diameter? Double the length?", "a": "Force almost 16 times more; 8 times less (p308)."},
        {"q": "Finger spring dimensions?", "a": "Active arm 12-15 mm, helix 3 mm, retentive arm 4-5 mm (p308)."},
        {"q": "Z spring?", "a": "0.5 mm double cantilever; open helices 2-3 mm (p309-310)."},
        {"q": "Buccal canine retractor types?", "a": "Supported 0.5 mm; self supported 0.7 mm (p312)."}
    ],
    "appl_ch25_screws_baseplate_management": [
        {"q": "Base plate thickness?", "a": "1.5 - 2 mm (p316)."},
        {"q": "Anterior bite plane?", "a": "Deep bite: posterior teeth erupt (p317)."},
        {"q": "Posterior bite plane?", "a": "Crossbite: removes interference (p317)."},
        {"q": "Hours of wear?", "a": "24 hours, meals included (p317)."},
        {"q": "Three screw movements?", "a": "Expansion; buccal or labial; distal or mesial (p312)."}
    ],
    "appl_ch26_movements_banding_bonding": [
        {"q": "Acid etching: who and when?", "a": "Buonocore, 1955 (p325)."},
        {"q": "Etchant, time, depth?", "a": "30-50% phosphoric acid; 45-60 seconds; 20-25 microns (p325, p327)."},
        {"q": "Torquing versus uprighting?", "a": "Root labio-lingual versus root mesio-distal (p320)."},
        {"q": "Steps in banding?", "a": "Separation, selection, pinching, fixing attachments, cementation (p321)."},
        {"q": "Disadvantages of bonding?", "a": "Bond failure, enamel loss, enamel fracture (p327)."}
    ],
    "appl_ch26_passive_components": [
        {"q": "Passive components?", "a": "Bands, brackets, buccal tubes, lingual attachments, lock pins, ligature wire (p327)."},
        {"q": "Molar band size?", "a": "0.005 or 0.006 x 0.180 inch (p327)."},
        {"q": "Edgewise slot?", "a": "Horizontal, facing labially (p328)."},
        {"q": "Ceramic brackets: material?", "a": "Aluminum oxide or zirconium oxide (p329)."},
        {"q": "Ligature wire diameter?", "a": "0.009 to 0.011 inch (p330)."}
    ],
    "appl_ch26_active_components": [
        {"q": "Nitinol drawbacks?", "a": "No bends, loops, soldering or welding (p333)."},
        {"q": "T.M.A.?", "a": "Beta titanium: Goldberg and Burstone; weldable (p333)."},
        {"q": "Class II elastics?", "a": "Lower molars to upper anteriors (p334)."},
        {"q": "Class III elastics?", "a": "Upper molars to lower anteriors (p334)."},
        {"q": "Brass separating wire?", "a": "0.5 or 0.6 mm (p337)."}
    ],
    "appl_ch26_techniques_stages": [
        {"q": "Edgewise year and slot?", "a": "1928; 0.022 x 0.028 inch (p339)."},
        {"q": "Three orders of bends?", "a": "In-out; tipback; torque (p339)."},
        {"q": "Begg concept?", "a": "Light differential force and tipping, three stages (p340)."},
        {"q": "Straight wire?", "a": "Andrews, 1970's; programmed bracket (p341)."},
        {"q": "Sliding mechanics wire?", "a": ".018 x .025 or .019 x .025 inch stainless steel (p342)."}
    ],
    "appl_ch27_functional_general_principles": [
        {"q": "Functional appliances: source of force?", "a": "The oro-facial musculature (p347)."},
        {"q": "Two treatment principles?", "a": "Force application and force elimination (p348)."},
        {"q": "Three basic components?", "a": "Bite planes, shields or screens, construction bite (p349)."},
        {"q": "Optimum age?", "a": "10 years to the pubertal growth phase (p351)."},
        {"q": "Visual treatment objective?", "a": "Bring the mandible forward; an improved profile is a positive indication (p353)."}
    ],
    "appl_ch27_vestibular_screen_lip_bumper": [
        {"q": "Vestibular screen: who and when?", "a": "Newell, 1912 (p353)."},
        {"q": "Main use of the screen?", "a": "Interception of mouth breathing (p354)."},
        {"q": "Wax relief?", "a": "2-3 mm (p354)."},
        {"q": "Lip bumper wire and tube?", "a": "0.9 mm wire; 0.93 mm round tubes (p355-356)."},
        {"q": "Denholtz appliance?", "a": "A maxillary lip bumper (p356)."}
    ],
    "appl_ch27_activator": [
        {"q": "Activator: who, where, when?", "a": "Viggo Andresen, Denmark, 1908 (p356)."},
        {"q": "Usual construction bite?", "a": "4-5 mm forward, 2-3 mm open beyond the freeway space (p357)."},
        {"q": "H versus V activator?", "a": "Marked advancement for horizontal growers; marked opening for vertical growers (p358)."},
        {"q": "Class II trimming?", "a": "Load maxillary mesio-lingual and mandibular disto-lingual surfaces (p362)."},
        {"q": "Viscoelastic property: who?", "a": "Harvold, Woodside and Herren (p357)."}
    ],
    "appl_ch27_activator_modifications": [
        {"q": "Bow activator?", "a": "Schwarz; split halves with an elastic bow (p362-363)."},
        {"q": "Activator for Class III?", "a": "Wunderer: anterior screw (p363)."},
        {"q": "Modification without wire?", "a": "Propulsor (p363)."},
        {"q": "Karwetzky types?", "a": "I: Class II division 1; II: Class III; III: asymmetric (p365)."},
        {"q": "Herren: force per mm?", "a": "100 gm (p366)."}
    ],
    "appl_ch27_function_regulator_frankel": [
        {"q": "FR 1a, 1b, 1c?", "a": "Class I; Class II div 1 up to 5 mm overjet; more than 7 mm (p367)."},
        {"q": "FR 3 lip pads?", "a": "In the maxillary vestibule, larger, teardrop shaped (p370)."},
        {"q": "Lingual crossover wire?", "a": "1.25 mm (p369)."},
        {"q": "Frankel's maximum advancement?", "a": "2.5 to 3 mm (p372)."},
        {"q": "Wear time?", "a": "2-4 hours, then 4-6 hours after 3 weeks, full time after 2 months (p373)."}
    ],
    "appl_ch27_bionator_twin_block": [
        {"q": "Bionator: who and when?", "a": "Balters, early 1950's (p373)."},
        {"q": "Bionator wires?", "a": "Palatal arch 1.2 mm; vestibular wire 0.9 mm (p374)."},
        {"q": "Twin block angle?", "a": "45 degrees (p375)."},
        {"q": "Twin block bite?", "a": "5-7 mm forward, 3-5 mm open (p375)."},
        {"q": "Concorde face bow forces?", "a": "200 grams a side for 8-10 hours; 150 gms intermaxillary (p375-376)."}
    ],
    "appl_ch27_herbst_jasper_jumper": [
        {"q": "Who reintroduced the Herbst?", "a": "Hans Pancherz, 1979 (p376)."},
        {"q": "Tube and plunger sites?", "a": "Upper first molar; lower first premolar (p377)."},
        {"q": "Common site of breakage?", "a": "Lower premolar area (p379)."},
        {"q": "Jasper module length?", "a": "Measured distance plus 12 mm (p379)."},
        {"q": "Jasper effect ratio?", "a": "Skeletal to dento-alveolar 40:60 (p380)."}
    ],
    "appl_ch28_orthopaedic_force_head_gear": [
        {"q": "Orthopaedic force?", "a": "Over 400 grams (p383)."},
        {"q": "Hours of wear?", "a": "12-14 hours a day (p383)."},
        {"q": "Face bow wires?", "a": "Outer 1.5 mm; inner 1.25 mm (p384)."},
        {"q": "Centre of resistance of the maxilla?", "a": "Posterosuperior aspect of the zygomaticomaxillary suture (p385)."},
        {"q": "Force above the molar's centre of resistance?", "a": "Distal root tipping (p385)."}
    ],
    "appl_ch28_head_gear_types_uses": [
        {"q": "Types of head gear?", "a": "Cervical, occipital, combination (p386)."},
        {"q": "Cervical head gear indication?", "a": "Low mandibular angle cases (p386)."},
        {"q": "Anchorage force and wear?", "a": "300 gms/side; about 10 hrs/day (p388)."},
        {"q": "Distalization wear?", "a": "At least 14 hrs/day (p388)."},
        {"q": "Unilateral distalization?", "a": "Longer outer bow on the side needing more force (p388)."}
    ],
    "appl_ch28_face_mask": [
        {"q": "Direction of pull?", "a": "15-20 degrees downward to the occlusal plane (p390)."},
        {"q": "Force per side?", "a": "About 1 pound, 450 gms (p390)."},
        {"q": "Hickham distribution?", "a": "15% head, 85% chin (p392)."},
        {"q": "Petit mask frame?", "a": "Single midline rod (p393)."},
        {"q": "Chin only anchorage: drawback?", "a": "May alter mandibular growth (p390)."}
    ],
    "appl_ch28_chin_cup": [
        {"q": "Two types of chin cup?", "a": "Occipital pull and vertical pull (p393)."},
        {"q": "Commonest type?", "a": "Occipital pull (p393)."},
        {"q": "Vertical pull indication?", "a": "Steep mandibular plane angle, excessive anterior facial height (p394)."},
        {"q": "Force at delivery?", "a": "150-300 grams per side (p394)."},
        {"q": "Final force?", "a": "450-700 grams per side (p394)."}
    ],
    "corr_ch29_goals_incisor_relationship": [
        {"q": "Define treatment plan.", "a": "An outline of all the measures that can be best instituted for a patient so as to offer maximum, long term benefits (p395)."},
        {"q": "Three goals?", "a": "Esthetics, function, stability (p395)."},
        {"q": "Incisor plan in mild Class II division 2?", "a": "Palatal root torque (p398)."},
        {"q": "Pseudo Class III: incisor plan?", "a": "Procline the maxillary incisors (p398)."},
        {"q": "Adult treatment options?", "a": "Tooth movement and surgery (p396)."}
    ],
    "corr_ch29_space_extraction_anchorage_retention": [
        {"q": "Space for 1 mm of retraction?", "a": "2 mm (p398)."},
        {"q": "Anchorage loss in extraction cases?", "a": "Almost 40% of the space (p399)."},
        {"q": "Upper-only extraction: final relation?", "a": "Class II molar, Class I canine (p399)."},
        {"q": "Lower-only extraction: final relation?", "a": "Class III molar, Class I canine (p399)."},
        {"q": "Three relapse factors?", "a": "Stretched periodontal ligament, unstable occlusion, continued growth pattern (p402)."}
    ],
    "corr_ch30_midline_diastema": [
        {"q": "Define midline diastema.", "a": "An anterior midline spacing between the two maxillary central incisors (p403)."},
        {"q": "Blanch test positive means?", "a": "Thick and fleshy labial frenum (p404-406)."},
        {"q": "Split labial bow wire?", "a": "0.7 mm hard stainless steel (p406)."},
        {"q": "M spring activation?", "a": "Close the three helices (p407)."},
        {"q": "Retainer of choice?", "a": "Lingual bonded retainer (p407)."}
    ],
    "corr_ch30_spacing_crowding_rotations": [
        {"q": "Two types of rotation?", "a": "Mesio-lingual or disto-buccal; disto-lingual or mesio-buccal (p412)."},
        {"q": "Rotated posterior tooth: space?", "a": "Occupies more; derotation gains space (p412)."},
        {"q": "Fibres causing relapse of rotation?", "a": "Supra-alveolar and transeptal gingival fibres (p414)."},
        {"q": "Pericision?", "a": "Circumferential supracrestal fibrotomy: gingival fibres incised to prevent relapse (p414)."},
        {"q": "Best for generalized spacing?", "a": "Fixed appliance with elastic chain or thread (p410)."}
    ],
    "corr_ch31_class_ii_division_1": [
        {"q": "Define Class II division 1.", "a": "A condition exhibiting Class II molar relationship with proclined maxillary anterior teeth (p415)."},
        {"q": "Lip trap?", "a": "Lower lip placed against the palatal surface of the upper incisors (p415)."},
        {"q": "Three approaches to skeletal Class II?", "a": "Growth modification, camouflage, surgical correction (p418-419)."},
        {"q": "Late growth, mandibular deficiency?", "a": "Herbst appliance or Jasper Jumper (p420)."},
        {"q": "Teeth most often extracted for camouflage?", "a": "First premolars (p420)."}
    ],
    "corr_ch31_class_ii_division_2": [
        {"q": "Define Class II division 2.", "a": "Class II molar relationship with retroclined upper centrals that are overlapped by the lateral incisors (p423)."},
        {"q": "Profile and face?", "a": "Pleasing straight profile, broad square face (p423)."},
        {"q": "Path of closure?", "a": "Backward (p423)."},
        {"q": "Torquing springs do what?", "a": "Move upper incisor roots lingually and crowns buccally (p424)."},
        {"q": "Before a functional appliance?", "a": "Procline the maxillary incisors to resemble division 1 (p424)."}
    ],
    "corr_ch32_class_iii_malocclusion": [
        {"q": "Class III molar relation?", "a": "Mesio-buccal cusp of the upper first molar occludes between the mandibular first and second molars (p425)."},
        {"q": "Profile in Class III?", "a": "Concave (p425)."},
        {"q": "Pseudo Class III: cause?", "a": "Occlusal prematurities with habitual forward positioning of the mandible (p425-427)."},
        {"q": "Growing patient, maxillary retrusion?", "a": "Frankel III; face mask if severe (p432)."},
        {"q": "Surgery after growth?", "a": "Le Fort I advancement or mandibular set back (p432)."}
    ],
    "corr_ch33_open_bite": [
        {"q": "Define anterior open bite.", "a": "A condition where there is no vertical overlap between the upper and lower anteriors (p433)."},
        {"q": "Greatest etiologic importance?", "a": "Nasopharyngeal airway obstruction and mouth breathing (p435)."},
        {"q": "Functional appliances for skeletal open bite?", "a": "FR IV or modified activator with posterior bite blocks (p436)."},
        {"q": "Box elastics do what?", "a": "Extrude the upper and lower anteriors (p436)."},
        {"q": "Submerged teeth?", "a": "Ankylosed teeth in infraocclusion (p439)."}
    ],
    "corr_ch34_crossbite_classification_etiology": [
        {"q": "Define crossbite.", "a": "Abnormal occlusion in the transverse plane; also reverse overjet of one or more anterior teeth (p441)."},
        {"q": "Scissors bite?", "a": "Buccal non-occlusion: maxillary posteriors entirely buccal to the mandibular posteriors (p442)."},
        {"q": "Three types by nature?", "a": "Skeletal, dental, functional (p441)."},
        {"q": "Functional crossbite: cause?", "a": "Occlusal interferences deviating the mandible during closure (p443)."},
        {"q": "Low tongue position leads to?", "a": "Narrow upper arch and posterior crossbite (p443)."}
    ],
    "corr_ch34_crossbite_management": [
        {"q": "Tongue blade duration?", "a": "1-2 hours for about 2 weeks (p446)."},
        {"q": "Catlan's appliance angle?", "a": "45 degrees (p447)."},
        {"q": "Danger after 6 weeks of an inclined plane?", "a": "Anterior open bite from supra-eruption of the posteriors (p447)."},
        {"q": "Coffin spring wire?", "a": "1.25 mm omega shaped (p448)."},
        {"q": "Bilateral skeletal crossbite?", "a": "Rapid maxillary expansion (p448)."}
    ],
    "corr_ch35_deep_bite": [
        {"q": "Define deep bite.", "a": "Excessive vertical overlapping of the mandibular anteriors by the maxillary anteriors (p451)."},
        {"q": "Skeletal deep bite: mandibular rotation?", "a": "Upward and forward (p452)."},
        {"q": "Average inter-occlusal space?", "a": "2-4 mm in the premolar region (p454)."},
        {"q": "Bite plane clearance?", "a": "1.5 to 2 mm between the posteriors (p455)."},
        {"q": "Utility arch activation?", "a": "V bend in the buccal segment (p456)."}
    ],
    "corr_ch36_cleft_embryology_classification": [
        {"q": "Incidence of clefts?", "a": "1 in every 600-1000 births (p457)."},
        {"q": "Side most often involved?", "a": "Left, 70% of unilateral clefts (p457)."},
        {"q": "Tongue descends in which week?", "a": "7th week of intra-uterine life (p458)."},
        {"q": "Veau's group 3?", "a": "Complete unilateral clefts of soft palate, hard palate, lip and alveolar ridge (p460)."},
        {"q": "Kernahan block 9?", "a": "Soft palate (p461)."}
    ],
    "corr_ch36_cleft_management": [
        {"q": "Rule of ten?", "a": "10 weeks, 10 pounds, 10 grams% hemoglobin; Millard (p464)."},
        {"q": "Age for palate closure?", "a": "12-24 months (p464)."},
        {"q": "Aim of presurgical orthopaedics?", "a": "Upper arch form that conforms to the lower arch (p463)."},
        {"q": "Stage three work?", "a": "Anterior and buccal crossbite correction in the mixed dentition (p466)."},
        {"q": "Reasons for long term retention?", "a": "Inadequate bone, missing teeth, stretched scar tissue (p466)."}
    ],
    "surg_ch37_minor_procedures": [
        {"q": "Most commonly impacted tooth?", "a": "Maxillary permanent canine (p468)."},
        {"q": "When is an impacted canine favourable?", "a": "When its apex is close to its normal position (p469)."},
        {"q": "Limit of bone removal?", "a": "Maximum height of contour (p470)."},
        {"q": "Depth of pericision?", "a": "2 mm apical to the alveolar crest (p472)."},
        {"q": "Indication for corticotomy?", "a": "Dental proclination with spacing (p472)."}
    ],
    "surg_ch37_orthognathic_surgery": [
        {"q": "Five steps of orthognathic surgery?", "a": "Diagnosis, pre-surgical orthodontics, mock surgery, surgery and stabilization, post-surgical orthodontics (p473)."},
        {"q": "What is decompensation?", "a": "Positioning the teeth correctly over their supporting bone before surgery (p474)."},
        {"q": "Duration of intermaxillary fixation?", "a": "6-8 weeks (p478)."},
        {"q": "Vertical maxillary excess?", "a": "Le Fort I osteotomy with impaction (p475)."},
        {"q": "Mandibular retrognathism?", "a": "Sagittal split osteotomy with advancement (p475)."}
    ],
    "surg_ch38_retention_relapse": [
        {"q": "Define relapse.", "a": "The loss of any correction achieved by orthodontic treatment (p479)."},
        {"q": "Reorganization of principal and gingival fibres?", "a": "About 4 weeks and as much as 40 weeks (p480)."},
        {"q": "Author of the nine theorems? The tenth?", "a": "Riedel; Moyers (p481)."},
        {"q": "Raleigh Williams' first key?", "a": "Lower incisal edge on the A-P line or 1 mm in front of it (p483)."},
        {"q": "Four conditions with no retention?", "a": "Anterior crossbite, serial extraction, high canines in Class I extraction cases, posterior crossbite with steep cusps (p483)."}
    ],
    "surg_ch38_retainers": [
        {"q": "Hawley's appliance: year?", "a": "1920 (p484)."},
        {"q": "Begg retainer: chief advantage?", "a": "No cross-over wire between canine and premolar (p485)."},
        {"q": "Kesling positioner: drawbacks?", "a": "Difficulty in speech and TMJ problems (p486)."},
        {"q": "Retainer for a single derotated tooth?", "a": "Band and spur retainer (p488)."},
        {"q": "Retention of a mild Class III?", "a": "Reverse activator, FR 3 or Class III bionator (p490)."}
    ],
    "misc_ch39_soldering_welding": [
        {"q": "Soldering versus brazing?", "a": "Filler fuses below or above 450 degrees C (p491)."},
        {"q": "Composition of flux?", "a": "Borax glass 55%, boric acid 35%, silica 10% (p492)."},
        {"q": "Three anti-fluxes?", "a": "Lead pencil markings, graphite lines, iron rouge (p492)."},
        {"q": "Maximum welding time?", "a": "1/10th of a second (p495)."},
        {"q": "Electrode for thick material?", "a": "Narrow (p495)."}
    ],
    "misc_ch39_study_models": [
        {"q": "Anatomic to artistic ratio?", "a": "3:1 (p496)."},
        {"q": "Tray clearance?", "a": "Around 3 mm (p497)."},
        {"q": "Buccal cuts: lower and upper?", "a": "60 and 65 degrees to the back (p499)."},
        {"q": "Lower posterior cuts?", "a": "115 degrees, 13-15 mm (p499)."},
        {"q": "Upper anterior cuts?", "a": "30 degrees, meeting at the midline (p499)."}
    ],
    "misc_ch39_acrylization": [
        {"q": "Why soak the cast?", "a": "To prevent monomer being absorbed into dry plaster (p501)."},
        {"q": "Disadvantages of salt and pepper?", "a": "Uneven thickness, time consuming, high risk of porosity (p502)."},
        {"q": "Pressure pot time?", "a": "Not less than 10 minutes (p502)."},
        {"q": "Thermoplastic sheet temperature?", "a": "220 degrees C (p502)."}
    ],
    "misc_ch40_basis_of_genetics": [
        {"q": "Father of Modern Genetics?", "a": "Gregor Mendel (p504)."},
        {"q": "Size of a gene?", "a": "300 to 1000 nucleotide pairs (p505)."},
        {"q": "Chromosomes in man?", "a": "46: 44 autosomes and 2 sex chromosomes (p506)."},
        {"q": "Turner's syndrome?", "a": "Female with one X chromosome missing (p506)."},
        {"q": "Three structural disorders?", "a": "Translocation, deletion, ring chromosome (p506)."}
    ],
    "misc_ch40_genetics_in_orthodontics": [
        {"q": "Three patterns of transmission?", "a": "Repetitive, discontinuous, variable (p505)."},
        {"q": "Butler's field theory: which tooth of a field varies more?", "a": "The distal one, e.g. the lateral incisor (p507)."},
        {"q": "Commonest genetic study?", "a": "Pedigree study (p508)."},
        {"q": "Kussel, 1836?", "a": "Skeletal and dental malocclusion can be transmitted from one generation to another (p507)."},
        {"q": "Monozygotic twins?", "a": "From a single fertilized ovum; identical genes (p507-508)."}
    ],
    "misc_ch41_computers_applications": [
        {"q": "Data versus information?", "a": "Raw facts versus data placed into a meaningful context (p509)."},
        {"q": "Parts of the CPU?", "a": "Arithmetic logic unit, registers, control section, internal bus (p510)."},
        {"q": "Three groups of uses?", "a": "Administrative, clinical, other (p512)."},
        {"q": "E.D.P.R.?", "a": "Electronic dental patient record (p513)."}
    ],
    "misc_ch41_computerized_cephalometrics": [
        {"q": "Time saved by computerized cephalometry?", "a": "Done in 10% of the manual time (p517)."},
        {"q": "First company in the field?", "a": "Rocky Mountain Orthodontics, 1960's (p517)."},
        {"q": "Non-radiographic system?", "a": "Digi Graph (p518)."},
        {"q": "System with double digitization?", "a": "PorDios (p518)."},
        {"q": "Why is NMR safer?", "a": "No ionizing radiation and no dye injection (p519)."}
    ],
    "misc_ch42_adult_scope_diagnosis": [
        {"q": "Who is an adult?", "a": "One who is fully grown: most males of 18 or 19, most females of 16 (p521)."},
        {"q": "Increase from 1970 to 1990?", "a": "800% (p521)."},
        {"q": "Basic difference from a child?", "a": "No growth potential, only tooth movement (p523)."},
        {"q": "Six contraindications (Barrer)?", "a": "Severe skeletal discrepancy, advanced disease, excessive bone loss, unsatisfactory result, poor stability prognosis, lack of motivation (p524)."},
        {"q": "Routine extra films?", "a": "Periapical, occlusal and TMJ (p525)."}
    ],
    "misc_ch42_adult_treatment": [
        {"q": "Effect of bone loss on the centre of resistance?", "a": "It moves apically (p524)."},
        {"q": "Least difficult movement?", "a": "Extrusion (p524)."},
        {"q": "Highest relapse factor?", "a": "Rotation (p524)."},
        {"q": "Profitt's three areas?", "a": "Comprehensive, adjunctive, surgical (p526)."},
        {"q": "Adjunctive procedures?", "a": "Uprighting, forced eruption, alignment (p527)."}
    ],
    "intro_ch01_definition_aims_scope": [
        {"q": "Jackson's triad?", "a": "Functional efficiency, structural balance, esthetic harmony (p20)."},
        {"q": "Who coined the term orthodontics?", "a": "le Felon (p19)."},
        {"q": "Define preventive orthodontics.", "a": "Actions taken to preserve the integrity of what appears normal for that age (p21-22)."},
        {"q": "Three tissue systems involved?", "a": "Dentition, skeleton, facial and jaw musculature (p21)."},
        {"q": "Which teeth are at high risk of trauma?", "a": "Severely proclined teeth (p20)."}
    ],
    "intro_ch01_history_of_orthodontics": [
        {"q": "Father of Modern Orthodontics?", "a": "Edward H. Angle, 1855 - 1930 (p23)."},
        {"q": "Bandelette?", "a": "Fauchard, 1723; expanded the dental arch (p22)."},
        {"q": "Baker's anchorage?", "a": "Intermaxillary elastics, 1893 (p23)."},
        {"q": "Cephalometric radiography?", "a": "Broadbent and Hofarath, 1931 (p23)."},
        {"q": "Acid etch technique?", "a": "Buonocore, 1955 (p23)."},
        {"q": "Monobloc?", "a": "Pierre Robin, 1902 (p24)."}
    ],
    "growth_ch02_definitions_factors_concepts": [
        {"q": "Moyers' definition of growth?", "a": "Quantitative aspect of biologic development per unit of time (p25)."},
        {"q": "Todd's definition of development?", "a": "Progress towards maturity (p26)."},
        {"q": "Pre-pubertal spurt?", "a": "Boys 14-16, girls 11-13 years (p27)."},
        {"q": "Tissue that reaches almost 200% of adult size?", "a": "Lymphoid (p28)."},
        {"q": "Head share of body length: 3rd IU month, birth, adult?", "a": "50%, 30%, 12% (p28)."}
    ],
    "growth_ch02_methods_of_studying_growth": [
        {"q": "Who introduced growth implants?", "a": "Bjork, 1969 (p31)."},
        {"q": "Implant size and metal?", "a": "1.5 mm by 0.5 mm, tantalum (p31)."},
        {"q": "Five vital dyes?", "a": "Alizarin Red 5, Acid Alizarin Blue, Trypon Blue, tetracycline, lead acetate (p30)."},
        {"q": "Crudest growth data?", "a": "Opinion (p29)."},
        {"q": "Natural markers?", "a": "Nutrient canals, lines of arrested growth, trabeculae (p32)."}
    ],
    "growth_ch02_bone_growth_osteogenesis": [
        {"q": "Define cortical drift.", "a": "Growth movement towards the depositing surface (p33)."},
        {"q": "Primary displacement?", "a": "Due to the bone's own growth (p33)."},
        {"q": "Secondary displacement?", "a": "Due to growth of an adjacent bone (p33)."},
        {"q": "Enzyme that calcifies cartilage matrix?", "a": "Alkaline phosphatase (p34)."},
        {"q": "Osteocytes?", "a": "Osteoblasts entrapped between two lamellae (p34)."}
    ],
    "growth_ch02_theories_of_growth": [
        {"q": "Sutural theory?", "a": "Sicher (p34)."},
        {"q": "Cartilaginous theory?", "a": "James Scott; nasal septum as pacemaker (p34-35)."},
        {"q": "Periosteal matrix produces?", "a": "Transformation (p36)."},
        {"q": "Capsular matrix produces?", "a": "Translation (p36)."},
        {"q": "van Limborgh's theory?", "a": "Multi-factorial, 1970 (p36)."},
        {"q": "Counterpart of the nasomaxillary complex?", "a": "Anterior cranial fossa (p37)."}
    ],
    "growth_ch03_cranial_base": [
        {"q": "Principal growth cartilage of the cranial base?", "a": "Spheno-occipital synchondrosis (p48)."},
        {"q": "Its closure?", "a": "Average 13-15 years, fused by 20 (p48-49)."},
        {"q": "Flexion at the 10th week?", "a": "About 65 degrees (p42)."},
        {"q": "Ossification centres: occipital, temporal, ethmoid, sphenoid?", "a": "7, 11, 3 and at least 15 (p41)."},
        {"q": "Adult size at birth?", "a": "55-60% (p49)."}
    ],
    "growth_ch03_prenatal_maxilla_palate": [
        {"q": "When do palatal shelves turn horizontal?", "a": "Seventh week (p44)."},
        {"q": "What forms the premaxillary region?", "a": "Fronto-nasal process (p44)."},
        {"q": "First contact of the shelves?", "a": "Central region of the secondary palate, behind the premaxilla (p45)."},
        {"q": "Mid-palatal suture ossifies by?", "a": "12-14 years (p45)."},
        {"q": "Maxillary sinus forms?", "a": "Around the 3rd intra-uterine month (p45)."}
    ],
    "growth_ch03_prenatal_mandible": [
        {"q": "Meckel's cartilage arises from?", "a": "First branchial arch, 41st - 45th day (p45)."},
        {"q": "Five remnants of Meckel's cartilage?", "a": "Mental ossicles, incus and malleus, spine of sphenoid, anterior ligament of malleus, spheno-mandibular ligament (p46)."},
        {"q": "First mandibular ossification?", "a": "6th week, at the mental and incisive bifurcation (p46)."},
        {"q": "Three endochondral areas?", "a": "Condylar, coronoid, mental (p46)."},
        {"q": "Condylar cartilage fuses with the ramus?", "a": "By about 4 months (p46)."}
    ],
    "growth_ch03_postnatal_maxilla": [
        {"q": "Three mechanisms of maxillary growth?", "a": "Displacement, sutures, surface remodeling (p49)."},
        {"q": "Primary displacement is due to?", "a": "Posterior growth of the tuberosity (p49)."},
        {"q": "Five sutures?", "a": "Fronto-nasal, fronto-maxillary, zygomatico-temporal, zygomatico-maxillary, pterygo-palatine (p49-50)."},
        {"q": "Descent of the palate?", "a": "Nasal floor resorbs, palatal side deposits (p50)."},
        {"q": "Sinus wall that does not resorb?", "a": "Mesial (p51)."}
    ],
    "growth_ch03_postnatal_mandible": [
        {"q": "Ramus remodeling?", "a": "Anterior resorption, posterior deposition (p51-52)."},
        {"q": "Carry away phenomenon?", "a": "Soft tissues carry the mandible forwards; condyle grows secondarily (p54)."},
        {"q": "Condylar growth peak?", "a": "12 1/2 - 14 years (p54)."},
        {"q": "Point B?", "a": "Deepest point of the concavity above the mental protuberance (p53)."},
        {"q": "Coronoid growth principle?", "a": "Enlarging V (p54)."}
    ],
    "growth_ch04_tooth_development_gum_pads": [
        {"q": "Dental lamina appears?", "a": "Around the 6th week (p55)."},
        {"q": "Dental sac forms?", "a": "Cementum and periodontal ligament (p56)."},
        {"q": "Lateral sulcus?", "a": "Between the canine and first deciduous molar segments (p58)."},
        {"q": "Segments in a gum pad?", "a": "Ten (p58)."},
        {"q": "Neonatal teeth?", "a": "Erupt during the first month of age (p59)."}
    ],
    "growth_ch04_deciduous_permanent_chronology": [
        {"q": "Deciduous eruption sequence?", "a": "A - B - D - C - E (p59)."},
        {"q": "Primate spaces?", "a": "Mesial to upper canines, distal to lower canines (p59)."},
        {"q": "First deciduous tooth?", "a": "Mandibular central incisor (p59)."},
        {"q": "Upper permanent canine erupts?", "a": "11-12 years (p64)."},
        {"q": "What reduces deciduous deep bite?", "a": "Molar eruption, incisor attrition, forward mandibular growth (p60)."}
    ],
    "growth_ch04_mixed_dentition": [
        {"q": "Leeway space values?", "a": "Upper 1.8 mm, lower 3.4 mm (p66)."},
        {"q": "Incisal liability values?", "a": "Upper about 7 mm, lower about 5 mm (p62)."},
        {"q": "Distal step leads to?", "a": "Class II (p62)."},
        {"q": "Early shift uses?", "a": "Primate space (p61)."},
        {"q": "Late shift uses?", "a": "Leeway space (p61)."},
        {"q": "Ugly duckling stage?", "a": "8 - 9 years, Broadbent (p66)."}
    ],
    "growth_ch05_oral_functions": [
        {"q": "Six phases of mastication?", "a": "Preparatory, food contact, crushing, tooth contact, guiding, centric occlusion (p67-68)."},
        {"q": "Who outlined them?", "a": "Murphy (p67)."},
        {"q": "Infantile swallow: mandible stabilised by?", "a": "Seventh nerve muscles and the interposed tongue (p68)."},
        {"q": "Mature swallow is seen?", "a": "After a year of life (p68)."},
        {"q": "Pharyngeal phase starts at?", "a": "Faucial pillars (p69)."},
        {"q": "Phonation?", "a": "Production of basic notes in the larynx (p70)."}
    ],
    "growth_ch05_buccinator_trajectories": [
        {"q": "Buccinator band is anchored at?", "a": "Pharyngeal tubercle (p71)."},
        {"q": "What opposes the buccinator mechanism?", "a": "The tongue (p71)."},
        {"q": "Vertical buttresses of the maxilla?", "a": "Fronto-nasal, malar-zygomatic, pterygoid (p71)."},
        {"q": "Teeth of the pterygoid buttress?", "a": "Second and third molars (p72)."},
        {"q": "Main mandibular trajectory?", "a": "Condyle to condyle along the symphysis (p72)."},
        {"q": "Basis of Wolff's law?", "a": "Just the quantity and shape needed, with greatest economy of structure (p72)."}
    ],
    "occ_ch08_classification_heredity": [
        {"q": "Graber's two groups?", "a": "General and local factors (p99)."},
        {"q": "White and Gardiner's groups?", "a": "Dental base, pre-eruption, post-eruption (p100)."},
        {"q": "Moyer's heads?", "a": "Seven (p100)."},
        {"q": "Traits listed by Lundstrom?", "a": "Tooth size, shape, number, arch dimensions, crowding/spacing, overjet, inter-arch variations, frenum (p101)."},
        {"q": "Genetic craniofacial distances by?", "a": "Harris and Johnson (p101)."}
    ],
    "occ_ch08_general_factors": [
        {"q": "Teeth of congenital syphilis?", "a": "Hutchinson's incisors and mulberry molars (p102)."},
        {"q": "Missing bone in cleidocranial dysostosis?", "a": "Clavicle (p102)."},
        {"q": "Milwaukee braces retard?", "a": "Mandibular growth (p103)."},
        {"q": "Hypothyroidism and eruption?", "a": "Delayed; deciduous teeth over-retained (p113)."},
        {"q": "Contra-indication in hyperthyroidism?", "a": "Osteoporosis (p113)."},
        {"q": "Posture as a cause?", "a": "Not proved; may accentuate (p113)."}
    ],
    "occ_ch08_local_factors": [
        {"q": "Supplemental tooth?", "a": "Extra tooth resembling a normal tooth (p103-104)."},
        {"q": "Shape of a mesiodens?", "a": "Usually conical (p104)."},
        {"q": "Most commonly missing tooth?", "a": "Third molar (p104)."},
        {"q": "Test for an abnormal frenum?", "a": "Blanch test (p109)."},
        {"q": "Early loss of deciduous second molar?", "a": "First permanent molar shifts forward (p109)."},
        {"q": "Submerged tooth?", "a": "Ankylosed tooth below the normal level (p112)."}
    ],
    "occ_ch09_thumb_sucking": [
        {"q": "Normal age limit for thumb sucking?", "a": "3 1/2 - 4 years (p115)."},
        {"q": "Trident of factors?", "a": "Duration, frequency, intensity (p117)."},
        {"q": "Oral drive theory?", "a": "Sears and Wise, 1950 (p116)."},
        {"q": "Rooting reflex disappears?", "a": "7 - 8 months (p116)."},
        {"q": "Beta hypothesis?", "a": "Dunlop: conscious, purposeful repetition (p119)."},
        {"q": "Chemicals used?", "a": "Pepper, quinine, asafetida (p120)."}
    ],
    "occ_ch09_tongue_thrust": [
        {"q": "Tongue thrust: contact with?", "a": "Any teeth anterior to the molars during swallowing (p120)."},
        {"q": "Etiology by?", "a": "Fletcher (p120)."},
        {"q": "Simple type: teeth in swallowing?", "a": "In normal contact (p121)."},
        {"q": "Complex type?", "a": "Teeth apart swallow (p121)."},
        {"q": "Type III?", "a": "Deforming lateral tongue thrust (p120)."}
    ],
    "occ_ch09_mouth_breathing": [
        {"q": "Types of mouth breathers?", "a": "Obstructive, habitual, anatomic (p122)."},
        {"q": "Posture changes?", "a": "Mandible lowered, tongue down and forward, head back (p122)."},
        {"q": "Facial picture?", "a": "Long face syndrome, adenoid facies (p122)."},
        {"q": "Rhinomanometry measures?", "a": "Nasal air flow and resistance (p124)."},
        {"q": "Appliance?", "a": "Vestibular screen (p124)."}
    ],
    "occ_ch09_bruxism_lip_nail_biting": [
        {"q": "Bruxomania?", "a": "Day time grinding (p124)."},
        {"q": "Morning sign of bruxism?", "a": "Muscle pain on waking (p124)."},
        {"q": "Night guards act by?", "a": "Removing interference, preventing wear, breaking neuromuscular adaptation (p125)."},
        {"q": "Lip biting appliance?", "a": "Lip bumper (p125)."},
        {"q": "Nut notch?", "a": "Notched wear from cracking hard nuts (p125-126)."}
    ],
    "occ_ch10_prevalence_hld_tpi": [
        {"q": "Prevalence in Madras and Delhi?", "a": "19.6% (1965) and 90% (1968) (p127)."},
        {"q": "Index defined by?", "a": "Russell (p128)."},
        {"q": "HLD index by?", "a": "Harry L. Draker, 1960 (p128)."},
        {"q": "HLD instrument?", "a": "Boley gauge (p128)."},
        {"q": "Physical handicap score?", "a": "13 (tentative) and over (p129)."},
        {"q": "TPI high range?", "a": "Above 4.5 (p130)."}
    ],
    "occ_ch10_summary_of_indices": [
        {"q": "Master and Frankel?", "a": "1951; count of displaced or rotated teeth (p130)."},
        {"q": "Malalignment Index limits?", "a": "1.5 mm and 45 degrees (p130)."},
        {"q": "Occlusal Index?", "a": "Summers, 1966 (p131)."},
        {"q": "Syndromes in the Severity Estimate?", "a": "Six (p131)."},
        {"q": "Part of Salzmann's record needing live patients?", "a": "Six dento-facial deformities (p132)."}
    ],
}
