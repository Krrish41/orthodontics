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


def generate_svg_schematic(ch_id, title=""):
    """Return an original inline SVG schematic by topic ID, or an empty string if unknown."""
    if "occ_ch06_occlusion_terminology_curves_centric" in ch_id:
        return _svg_ch06_curves_centric()
    if "occ_ch06_eccentric_disclusion_andrews_keys" in ch_id:
        return _svg_ch06_andrews_keys()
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
}
