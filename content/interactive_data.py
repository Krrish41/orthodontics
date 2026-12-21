# -*- coding: utf-8 -*-
"""Interactive classification presets, spotters, comparison pairs and exam rubric for Orthodontics Pro."""

CLASSIFICATION_PRESETS = {
    "occ_ch06_occlusion_terminology_curves_centric": {
        "title": "Occlusion Terminology Explorer (OAS p73-74)",
        "types": [
            {
                "name": "Ideal Occlusion",
                "badge": "Theoretical Concept",
                "hemodynamics": "Pre-conceived | Idealized Principles",
                "summary": "A pre-conceived theoretical concept of occlusal structural and functional relationships that include idealized principles and characteristics that an occlusion should have."
            },
            {
                "name": "Physiologic Occlusion",
                "badge": "Adapted, No Pathology",
                "hemodynamics": "Deviates From Ideal | Esthetic | No Dysfunction",
                "summary": "Deviates in one or more ways from ideal yet is well adapted to that particular environment, is esthetic and shows no pathologic manifestations or dysfunction."
            },
            {
                "name": "Balanced / Functional Occlusion",
                "badge": "Excursions",
                "hemodynamics": "Equal Contacts | Highest Efficiency",
                "summary": "Balanced: balanced and equal contacts throughout the arch in all excursions. Functional: arrangement giving the highest efficiency during all excursive movements needed in function."
            },
            {
                "name": "Therapeutic Occlusion",
                "badge": "Treated",
                "hemodynamics": "Modified | At Least Physiologic",
                "summary": "Modified by appropriate therapeutic modalities to change a non-physiological occlusion to one that is at least physiologic if not ideal."
            },
            {
                "name": "Traumatic Occlusion / Trauma From Occlusion",
                "badge": "Periodontal Injury",
                "hemodynamics": "Abnormal Stress | Tissue Injury",
                "summary": "Traumatic occlusion: abnormal occlusal stress capable of producing or having produced periodontal injury. Trauma from occlusion: periodontal tissue injury caused by occlusal forces through abnormal occlusal contacts."
            }
        ]
    },
    "occ_ch06_eccentric_disclusion_andrews_keys": {
        "title": "Andrews' Six Keys Explorer (OAS p79-80)",
        "types": [
            {
                "name": "Key 1: Molar Inter-arch Relationship",
                "badge": "Molar Key",
                "hemodynamics": "MB Cusp in Groove | ML Cusp in Central Fossa",
                "summary": "Upper first molar mesio-buccal cusp in the groove of the lower first molar, mesio-lingual cusp in its central fossa; distal marginal ridge on the mesial marginal ridge of the lower second molar."
            },
            {
                "name": "Key 2 and 3: Angulation and Inclination",
                "badge": "Crown Axis",
                "hemodynamics": "Gingival Distal | Upper Incisors Positive",
                "summary": "Gingival part of the crown long axis distal to the occlusal part; upper incisors positive inclination, lower incisors very mild negative, posteriors negative."
            },
            {
                "name": "Key 4 and 5: No Rotation, Tight Contacts",
                "badge": "Arch Integrity",
                "hemodynamics": "Rotated Molars Need More Space",
                "summary": "No rotations (rotated posteriors occupy more space, rotated incisors less) and tight contacts between adjacent teeth."
            },
            {
                "name": "Key 6: Curve of Spee",
                "badge": "Max 1.5 mm",
                "hemodynamics": "Flat Occlusal Plane",
                "summary": "A normal occlusal plane according to Andrews should be flat, with the curve of Spee not exceeding 1.5 mm."
            }
        ]
    },
}

SPOTTER_HOTSPOTS = [
    {
        "id": "spot_ch06_curve_of_spee",
        "title": "Antero-posterior Occlusal Curve",
        "clue": "Arc from the lower canine tip along premolar and molar cusp tips continuing through the condyle.",
        "diagnosis": "Curve of Spee.",
        "viva_pearl": "Extended, it forms a circle of about 4 inch diameter; Andrews' sixth key limits it to 1.5 mm (p74, p80)."
    },
    {
        "id": "spot_ch06_canine_guidance",
        "title": "Lateral Excursion With Only Canines Touching",
        "clue": "Working-side canines in contact while all posterior teeth on both sides are apart.",
        "diagnosis": "Canine guided occlusion.",
        "viva_pearl": "Usually seen in young individuals with unworn dentition (p77)."
    },
]

COMPARISON_PAIRS = [
    {
        "id": "comp_cr_co",
        "title": "Centric Relation versus Centric Occlusion (OAS p75)",
        "table": [
            ["Centric relation", "Condyles most superior and retruded, disc interposed", "Ligamentous / terminal hinge position"],
            ["Centric occlusion", "Teeth in maximum intercuspation", "Inter-cuspal position / convenience occlusion; usually 1-2 mm forward of centric"]
        ]
    },
    {
        "id": "comp_condylar_incisal_guidance",
        "title": "Condylar versus Incisal Guidance (OAS p77)",
        "table": [
            ["Condylar guidance", "Discludes most distal posterior teeth", "Fixed anatomic factor"],
            ["Incisal guidance", "Discludes more mesial teeth", "Controllable by anterior tooth form and arrangement"]
        ]
    },
]

EXAM_RUBRIC_CRITERIA = [
    {
        "section": "1. Verbatim Definitions & Terms",
        "weight": "2 Marks",
        "criteria": "Exact OAS Reference definitions with page citation, no paraphrasing."
    },
    {
        "section": "2. Classifications With Authors",
        "weight": "3 Marks",
        "criteria": "Every system named with its author and year, each class described (Angle, Dewey, Lischer, Simon, Bennet, Ackerman-Proffit, Andrews' keys)."
    },
    {
        "section": "3. Principles, Landmarks & Clinical Features",
        "weight": "4 Marks",
        "criteria": "Molar relations, curves, contacts and clinical features of each class stated precisely with numbers."
    },
    {
        "section": "4. Comparison Tables",
        "weight": "3 Marks",
        "criteria": "Differentiate-between tables such as Class II division 1 versus division 2, true versus pseudo Class III, CR versus CO."
    },
    {
        "section": "5. Diagrams & Viva Numbers",
        "weight": "3 Marks",
        "criteria": "Labelled must-draw diagrams (molar relations, curves, Simon's planes) and exact numbers."
    },
]
