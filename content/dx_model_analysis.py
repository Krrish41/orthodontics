# -*- coding: utf-8 -*-
"""
Orthodontics Pro - Section 4: Diagnosis
Chapter 14: Model Analysis (OAS Reference, PDF pages 193-198)

Essay topics:
1. Model Analysis: Carey's Analysis and Ashley Howe's Analysis (Arch Length and Basal Arch Width)
2. Arch Width Analyses: Pont's Analysis, Linder Harth Index and Korkhaus Analysis
3. Bolton's Tooth Size Analysis and Mixed Dentition Analysis (Moyers, Radiographic Method)

Textbook headings (coverage list):
Introduction: study casts, three planes of space -> Topic 1, section 1
Carey's analysis: arch length (brass wire), tooth material, discrepancy, Table 1 inference -> Topic 1, sections 2-3
Arch perimeter analysis (upper cast) -> Topic 1, section 2
Ashley Howe's analysis: TTM, PMD, PMBAW, inference, PMBAW %, Table 2 -> Topic 1, section 4
Ponts analysis: uses, SI, MPV, MMV, CPV, CMV, inference -> Topic 2, sections 1-3
Linder Harth index -> Topic 2, section 4
Korkhaus analysis -> Topic 2, section 4
Bolton's analysis: sums of 12 and 6, overall ratio, anterior ratio, excess formulas -> Topic 3, sections 1-2
Moyers mixed dentition analysis; Table 3 probability tables -> Topic 3, sections 3-4
Mixed dentition analysis - radiographic method (formula) -> Topic 3, section 5
References -> not clinical content
"""

_MOYERS_COLS = "| 21/12 (%) | 19.5 | 20 | 20.5 | 21 | 21.5 | 22 | 22.5 | 23 | 23.5 | 24 | 24.5 | 25 | 25.5 |\n| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n"


def _moyers(rows):
    levels = ["95", "85", "75", "65", "50", "35", "25", "15", "5"]
    return _MOYERS_COLS + "\n".join("| " + lv + " | " + " | ".join(r.split()) + " |" for lv, r in zip(levels, rows))


_MAND_M = ["21.6 21.8 22.0 22.2 22.4 22.6 22.8 23.0 23.2 23.5 23.7 23.9 24.2",
           "20.8 21.0 21.2 21.4 21.6 21.9 22.1 22.3 22.5 22.7 23.0 23.2 23.4",
           "20.4 20.6 20.8 21.0 21.2 21.4 21.6 21.9 22.1 22.3 22.5 22.8 23.0",
           "20.0 20.2 20.4 20.6 20.9 21.1 21.3 21.5 21.8 22.0 22.2 22.4 22.7",
           "19.5 19.7 20.0 20.2 20.4 20.6 20.9 21.1 21.3 21.5 21.7 22.0 22.2",
           "19.0 19.3 19.5 19.7 20.0 20.2 20.4 20.7 20.9 21.1 21.3 21.5 21.7",
           "18.7 18.9 19.1 19.4 19.6 19.8 20.1 20.3 20.5 20.7 21.0 21.2 21.4",
           "18.2 18.5 18.7 18.9 19.2 19.4 19.6 19.9 20.1 20.3 20.5 20.7 20.9",
           "17.5 17.7 18.0 18.2 18.5 18.7 18.9 19.2 19.4 19.6 19.8 20.0 20.2"]
_MAND_F = ["20.8 21.0 21.2 21.5 21.7 22.0 22.2 22.5 22.7 23.0 23.3 23.6 23.9",
           "20.0 20.3 20.5 20.7 21.0 21.2 21.5 21.8 22.0 22.3 22.6 22.8 23.1",
           "19.6 19.8 20.1 20.3 20.6 20.8 21.1 21.3 21.6 21.9 22.1 22.4 22.7",
           "19.2 19.5 19.7 20.0 20.2 20.5 20.7 21.0 21.3 21.5 21.8 22.1 22.3",
           "18.7 19.0 19.2 19.5 19.8 20.0 20.3 20.5 20.8 21.1 21.3 21.6 21.8",
           "18.2 18.5 18.8 19.0 19.3 19.6 19.8 20.1 20.3 20.6 20.9 21.1 21.4",
           "17.9 18.1 18.4 18.7 19.0 19.0 19.5 19.7 20.0 20.3 20.5 20.8 21.0",
           "17.4 17.7 18.0 18.3 18.5 18.8 19.1 19.3 19.6 19.8 20.1 20.3 20.6",
           "16.7 17.0 17.2 17.5 17.8 18.1 18.3 18.6 18.9 19.1 19.3 19.6 19.8"]
_MAX_M = ["21.2 21.4 21.6 21.9 22.1 22.3 22.6 22.8 23.1 23.4 23.6 23.9 24.1",
          "20.6 20.9 21.1 21.3 21.6 21.8 22.1 22.3 22.6 22.8 23.1 23.3 23.6",
          "20.3 20.5 20.8 21.0 21.3 21.5 21.8 22.0 22.3 22.5 22.8 23.0 23.3",
          "20.0 20.3 20.5 20.8 21.0 21.3 21.5 21.8 22.0 22.3 22.5 22.8 23.0",
          "19.7 19.9 20.2 20.4 20.7 20.9 21.2 21.5 21.7 22.0 22.2 22.5 22.7",
          "19.3 19.6 19.9 20.1 20.4 20.6 20.9 21.1 21.4 21.6 21.9 22.1 22.4",
          "19.1 19.3 19.6 19.9 20.1 20.4 20.6 20.9 21.1 21.4 21.6 21.9 22.1",
          "18.8 19.0 19.3 19.6 19.8 20.1 20.3 20.6 20.8 21.1 21.3 21.6 21.8",
          "18.2 18.5 18.8 19.0 19.3 19.6 19.8 20.1 20.3 20.6 20.8 21.0 21.3"]
_MAX_F = ["24.1 21.6 21.7 21.8 21.9 22.0 22.2 22.3 22.5 22.6 22.8 22.9 23.1",
          "20.8 20.9 21.0 21.1 21.3 21.4 21.5 21.7 21.8 22.0 22.1 22.3 22.4",
          "20.4 20.5 20.6 20.8 20.9 21.0 21.2 21.3 21.5 21.6 21.8 21.9 22.1",
          "20.1 20.2 20.3 20.5 20.6 20.7 20.9 21.0 21.2 21.3 21.4 21.6 21.7",
          "19.6 19.8 19.9 20.1 20.2 20.3 20.5 20.6 20.8 20.9 21.0 21.2 21.3",
          "19.2 19.4 19.5 19.7 19.8 19.9 20.1 20.2 20.4 20.5 20.6 20.8 20.9",
          "18.9 19.1 19.2 19.4 19.5 19.6 19.8 19.9 20.1 20.2 20.3 20.5 20.6",
          "18.5 18.7 18.8 19.0 19.1 19.3 19.4 19.6 19.7 19.8 20.0 20.1 20.2",
          "17.8 18.0 18.2 18.3 18.5 18.6 18.8 18.9 19.1 19.2 19.3 19.4 19.5"]

CHAPTERS = [
    {
        "id": "dx_ch14_carey_ashley_howe",
        "title": "Model Analysis: Carey's Analysis and Ashley Howe's Analysis",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis",
        "reading_time": "8 min read",
        "key_points": [
            "Study models give a three dimensional view of the arches; model analysis studies them in all three planes - sagittal, vertical and transverse (OAS Reference, p193).",
            "Carey's analysis measures the discrepancy between arch length and tooth material on the lower cast; on the upper cast it is called arch perimeter analysis (p193).",
            "Arch length anterior to the first permanent molars is measured with a soft brass wire, mesial of one first molar to mesial of the other (p193).",
            "Tooth material: mesio-distal widths from second premolar to second premolar summed (p193).",
            "Carey inference: 0-2.5 mm proximal stripping; 2.5-5 mm extract second premolars; more than 5 mm extract first premolars (Table 1, p194).",
            "Ashley Howe considered crowding due to deficiency in arch width rather than arch length (p194).",
            "PMBAW is measured canine fossa to canine fossa, or from a point 8 mm below the crest of the inter-dental papilla distal to the canine (p195).",
            "PMBAW % = PMBAW x 100 / TTM; 37% or less extraction, 44% or more non-extraction, 37-44% borderline (p195)."
        ],
        "clinical_pearl": "Lay the brass wire over the cingula when the incisors are proclined, labial to them when retroclined, and over the incisal edges when they are well aligned - otherwise the measured arch length will be wrong (OAS Reference, p193).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Introduction",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** What is model analysis? Describe Carey's analysis and Ashley Howe's analysis with their inferences.
* **Short Notes:** (a) Carey's analysis; (b) Premolar basal arch width percentage; (c) Arch perimeter analysis.
* **Brief Answers:** (1) On which cast is Carey's analysis done? (2) Carey's inference for a 4 mm discrepancy; (3) Where is PMBAW measured if the canine fossa is not seen? (4) Ashley Howe's ideal PMBAW %; (5) What is TTM?

### Introduction *(OAS Reference, p193)*
Study casts are essential diagnostic aids. The study models provide a **three dimensional view** of the maxillary and mandibular dental arches. Model analysis involves the study of the maxillary and mandibular dental arches in all the **three planes of space (sagittal, vertical and transverse)** and is a valuable tool in orthodontic diagnosis and treatment planning."""
            },
            {
                "title": "2. Carey's Analysis: Principle and Measurements",
                "content": """**Principle** *(OAS Reference, p193)*: Many malocclusions occur as a result of **discrepancy between arch length and tooth material**. Carey's analysis helps in determining the extent of the discrepancy. It is performed on the **lower cast**. The same analysis on the upper cast is called **Arch Perimeter Analysis**.

### Step-by-Step *(p193, read from the page image)*
1. **Determination of arch length:** the arch length anterior to the first permanent molar is measured using a **soft brass wire**. The wire is placed contacting the **mesial surface of the first permanent molar** of one side and is passed over the **buccal cusps of the premolars** and along the anteriors, and is continued on the opposite side in the same way up to the mesial surface of the opposite first permanent molar.

| Anterior teeth | Path of the brass wire |
| :--- | :--- |
| Proclined | Along the **cingulum** of anterior teeth |
| Retroclined | **Labial** to the teeth in the anterior segment |
| Well aligned | Over the **incisal edge** of anteriors |

2. **Determination of tooth material:** the mesio-distal width of the teeth anterior to the first molars (**second premolar to second premolar**) is measured and summed up.
3. **Determination of the discrepancy:** the difference between the arch length and tooth material."""
            },
            {
                "title": "3. Carey's Inference (Table 1)",
                "content": """*(OAS Reference, p194, Table 1, read from the page image)*

| Discrepancy | Inference |
| :--- | :--- |
| 0 - 2.5 mm | Minimal tooth material excess: **proximal stripping** to reduce tooth material |
| 2.5 - 5 mm | **Extraction of second premolars** |
| More than 5 mm | **Extraction of first premolars** |"""
            },
            {
                "title": "4. Ashley Howe's Analysis",
                "content": """**Principle** *(OAS Reference, p194)*: Ashley Howe considered tooth crowding to be due to **deficiency in arch width rather than arch length**. He found a relationship between the total width of the **12 teeth anterior to the second molars** and the width of the dental arch in the **first premolar region**.

### Measurements *(p194-195, Fig 1)*
| Measurement | How It Is Made |
| :--- | :--- |
| **Total tooth material (T.T.M.)** | Mesio-distal width of all teeth mesial to the second permanent molars measured with **dividers** (at the area of maximum contour, Fig 1.a) and summed. |
| **Premolar diameter (P.M.D.)** | Arch width from the tip of the buccal cusp of one first premolar to the tip of the buccal cusp of the opposite first premolar (Fig 1.b). |
| **Premolar basal arch width (P.M.B.A.W.)** | The canine fossa is found distal to the canine eminence; the width from canine fossa to canine fossa gives the arch width at the **apical base** (junction of basal bone and alveolar process). If the canine fossa is not clearly distinguishable, measure from a point **8 mm below the crest of the inter-dental papilla distal to the canine** (Fig 1.c). |

### Inference *(p195)*
* **PMBAW greater than PMD:** arch expansion is **possible**.
* **PMBAW less than PMD:** arch expansion is **not possible**.
* According to Ashley Howe, to achieve normal occlusion with a full complement of teeth, the basal arch width at the premolar region should be **44%** of the total tooth material. This ratio is called the **premolar basal arch width percentage**:

**P.M.B.A.W. % = P.M.B.A.W. x 100 / T.T.M.**

### Table 2: Ashley Howe's Analysis Inference *(p195, read from the page image)*
| PMBAW % | Inference |
| :--- | :--- |
| 37 or less | Need for extraction |
| 44 or more | Treatment by non-extraction |
| 37 to 44 | Borderline cases |"""
            },
            {
                "title": "5. Must-Draw Diagram: Carey's Brass Wire and Ashley Howe's Measurements",
                "content": """Draw a lower arch with the brass wire from the mesial of one first molar over the premolar buccal cusps and incisors to the opposite first molar; and an upper arch showing PMD (first premolar buccal cusp tips) and PMBAW (canine fossa to canine fossa). View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Carey's versus Ashley Howe's Analysis (OAS Reference, p193-195)",
                "headers": ["Feature", "Carey's", "Ashley Howe's"],
                "rows": [
                    ["Cause of crowding assumed", "Arch length versus tooth material discrepancy", "Deficiency in arch width"],
                    ["Cast", "Lower (upper = arch perimeter analysis)", "Not stated; measured at the first premolar region"],
                    ["Teeth measured", "Second premolar to second premolar", "12 teeth mesial to second molars (TTM)"],
                    ["Key value", "Discrepancy in mm", "PMBAW % (ideal 44%)"],
                    ["Extraction indicated", "2.5-5 mm second premolars; more than 5 mm first premolars", "PMBAW % 37 or less"]
                ]
            },
            {
                "title": "PMD versus PMBAW (OAS Reference, p194-195)",
                "headers": ["Feature", "PMD", "PMBAW"],
                "rows": [
                    ["Level", "Coronal - buccal cusp tips of first premolars", "Apical base - canine fossae"],
                    ["Alternative point", "-", "8 mm below crest of inter-dental papilla distal to canine"],
                    ["Use", "Compared with PMBAW", "PMBAW greater than PMD: expansion possible"]
                ]
            }
        ],
        "must_draw": "Lower arch with Carey's brass wire (mesial of first molar to mesial of opposite first molar over premolar buccal cusps) and the upper arch with PMD and PMBAW lines for Ashley Howe's analysis.",
        "viva_questions": [
            "What does model analysis study? (Answer: The maxillary and mandibular arches in all three planes - sagittal, vertical, transverse [p193].)",
            "Purpose of Carey's analysis? (Answer: To determine the extent of discrepancy between arch length and tooth material [p193].)",
            "On which cast is Carey's analysis done? (Answer: The lower cast [p193].)",
            "What is it called on the upper cast? (Answer: Arch perimeter analysis [p193].)",
            "What is used to measure arch length? (Answer: A soft brass wire [p193].)",
            "Wire path with proclined incisors? (Answer: Along the cingulum of anterior teeth [p193].)",
            "Wire path with retroclined incisors? (Answer: Labial to the teeth [p193].)",
            "Tooth material in Carey's analysis? (Answer: Second premolar to second premolar [p193].)",
            "Treatment for 0-2.5 mm discrepancy? (Answer: Proximal stripping [p194].)",
            "Treatment for discrepancy above 5 mm? (Answer: Extraction of first premolars [p194].)",
            "Ashley Howe's view of crowding? (Answer: Due to deficiency in arch width rather than arch length [p194].)",
            "What is PMD? (Answer: Width between buccal cusp tips of the first premolars [p194].)",
            "Where is PMBAW measured if the canine fossa is not seen? (Answer: From a point 8 mm below the crest of the inter-dental papilla distal to the canine [p195].)",
            "Formula for PMBAW %? (Answer: PMBAW x 100 / TTM [p195].)",
            "PMBAW % indicating non-extraction? (Answer: 44% or more [p195].)",
            "PMBAW % range for borderline? (Answer: 37 to 44% [p195].)"
        ]
    },
    {
        "id": "dx_ch14_pont_linder_harth_korkhaus",
        "title": "Arch Width Analyses: Pont's Analysis, Linder Harth Index and Korkhaus Analysis",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis",
        "reading_time": "6 min read",
        "key_points": [
            "Ponts (1909): measurement of the four maxillary incisors automatically establishes the arch width in the premolar and molar regions (OAS Reference, p195).",
            "Uses: whether the arch is narrow or normal, need for lateral expansion, and how much expansion is possible at premolars and molars (p195).",
            "MPV: distal pit of one upper first premolar to the other; MMV: mesial pit of one upper first molar to the other (p196).",
            "Pont: CPV = S.I. x 100 / 80; CMV = S.I. x 100 / 64 (p196).",
            "Measured value less than calculated value indicates the need for expansion (p196).",
            "Linder Harth: CPV = S.I. x 100 / 85; CMV = S.I. x 100 / 64 (p196).",
            "Korkhaus uses the Linder Harth formula plus the distance from the midpoint of the inter-premolar line to a point between the two maxillary incisors (p196).",
            "Korkhaus: increase in that distance denotes proclined upper anteriors; decrease denotes retroclined upper anteriors (p196)."
        ],
        "clinical_pearl": "Only the divisor for the premolar width changes between Pont (80) and Linder Harth (85); the molar divisor stays 64 in both (OAS Reference, p196).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Principle",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Describe Pont's analysis. How do the Linder Harth index and Korkhaus analysis differ from it?
* **Short Notes:** (a) Pont's index; (b) Linder Harth index; (c) Korkhaus analysis.
* **Brief Answers:** (1) Year of Pont's analysis; (2) Formula for CPV; (3) Where is MPV measured? (4) Inference when measured value is less than calculated; (5) What does an increased Korkhaus distance mean?

### Pont's Analysis: Principle *(OAS Reference, p195)*
**Ponts in 1909** presented a system whereby the measurement of the **four maxillary incisors** automatically established the width of the arch in the premolar and molar regions."""
            },
            {
                "title": "2. Uses (Indications) of Pont's Analysis",
                "content": """Pont's analysis helps in *(OAS Reference, p195)*:
* a. Determining whether the dental arch is **narrow or normal**.
* b. Determining the **need for lateral arch expansion**.
* c. Determining **how much expansion** is possible at the premolar and molar regions."""
            },
            {
                "title": "3. Pont's Analysis: Measurements, Formulas and Inference",
                "content": """*(OAS Reference, p195-196, Fig 2, read from the page images)*

| Value | How It Is Obtained |
| :--- | :--- |
| **Sum of incisors (S.I.)** | Mesio-distal widths of the **4 maxillary incisors** measured and summed. |
| **Measured premolar value (M.P.V.)** | Arch width from the **distal pit** of one upper first premolar to the distal pit of the opposite first premolar. |
| **Measured molar value (M.M.V.)** | Arch width from the **mesial pit** of one upper first molar to the mesial pit of the opposite first molar. |
| **Calculated premolar value (C.P.V.)** | Expected arch width in the premolar region: **S.I. x 100 / 80** |
| **Calculated molar value (C.M.V.)** | Expected arch width in the molar region: **S.I. x 100 / 64** |

### Inference *(p196)*
If the **measured value is less than the calculated value**, it indicates the **need for expansion**. Thus it is possible to determine how much expansion is needed in the molar and premolar regions."""
            },
            {
                "title": "4. Linder Harth Index and Korkhaus Analysis",
                "content": """### Linder Harth Index *(OAS Reference, p196)*
Very similar to Pont's analysis except that a new formula is proposed for the calculated values:
* **Calculated premolar value = S.I. x 100 / 85**
* **Calculated molar value = S.I. x 100 / 64**

### Korkhaus Analysis *(p196)*
* Also similar to Pont's analysis; it uses the **Linder Harth formula** to determine the ideal arch width in the premolar and molar regions.
* In addition it uses a measurement from the **midpoint of the inter-premolar line to a point between the two maxillary incisors**.
* According to Korkhaus, for a given width of upper incisors a specific value of this distance should exist.
* **Increase** in this measurement: **proclined** upper anterior teeth. **Decrease**: **retroclined** upper anteriors."""
            },
            {
                "title": "5. Must-Draw Diagram: Pont's Inter-premolar and Inter-molar Widths",
                "content": """Draw an upper arch with the four incisors bracketed (S.I.), a line between the distal pits of the first premolars (MPV) and a line between the mesial pits of the first molars (MMV), with CPV = S.I. x 100 / 80 and CMV = S.I. x 100 / 64 written beside; add the Korkhaus perpendicular from the inter-premolar line to the incisors. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Pont versus Linder Harth versus Korkhaus (OAS Reference, p195-196)",
                "headers": ["Feature", "Pont (1909)", "Linder Harth", "Korkhaus"],
                "rows": [
                    ["Calculated premolar value", "S.I. x 100 / 80", "S.I. x 100 / 85", "Linder Harth formula"],
                    ["Calculated molar value", "S.I. x 100 / 64", "S.I. x 100 / 64", "Linder Harth formula"],
                    ["Extra measurement", "-", "-", "Midpoint of inter-premolar line to point between maxillary incisors"],
                    ["Inference", "Measured less than calculated: expansion needed", "Same as Pont", "Increase: proclined; decrease: retroclined upper anteriors"]
                ]
            },
            {
                "title": "Measured Premolar versus Measured Molar Value (OAS Reference, p196)",
                "headers": ["Value", "From", "To"],
                "rows": [
                    ["MPV", "Distal pit of one upper first premolar", "Distal pit of the opposite first premolar"],
                    ["MMV", "Mesial pit of one upper first molar", "Mesial pit of the opposite first molar"]
                ]
            }
        ],
        "must_draw": "Upper arch for Pont's analysis: S.I. of four incisors, MPV between first premolar distal pits, MMV between first molar mesial pits, with the 80 / 85 / 64 divisors and the Korkhaus line.",
        "viva_questions": [
            "Who presented the analysis in 1909 relating incisor width to arch width? (Answer: Ponts [p195].)",
            "Which teeth give S.I.? (Answer: The four maxillary incisors [p195].)",
            "Three uses of Pont's analysis? (Answer: Narrow or normal arch; need for lateral expansion; how much expansion at premolars and molars [p195].)",
            "MPV is measured between? (Answer: Distal pits of the upper first premolars [p196].)",
            "MMV is measured between? (Answer: Mesial pits of the upper first molars [p196].)",
            "Pont's CPV formula? (Answer: S.I. x 100 / 80 [p196].)",
            "Pont's CMV formula? (Answer: S.I. x 100 / 64 [p196].)",
            "When is expansion needed? (Answer: When the measured value is less than the calculated value [p196].)",
            "Linder Harth CPV formula? (Answer: S.I. x 100 / 85 [p196].)",
            "Linder Harth CMV formula? (Answer: S.I. x 100 / 64 [p196].)",
            "Which formula does Korkhaus use? (Answer: Linder Harth's [p196].)",
            "Korkhaus extra measurement? (Answer: Midpoint of the inter-premolar line to a point between the two maxillary incisors [p196].)",
            "Increase in the Korkhaus value means? (Answer: Proclined upper anterior teeth [p196].)",
            "Decrease in the Korkhaus value means? (Answer: Retroclined upper anteriors [p196].)"
        ]
    },
    {
        "id": "dx_ch14_bolton_mixed_dentition",
        "title": "Bolton's Tooth Size Analysis and Mixed Dentition Analysis (Moyers and Radiographic Method)",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis",
        "reading_time": "10 min read",
        "key_points": [
            "Bolton: a ratio exists between the mesio-distal widths of maxillary and mandibular teeth; the analysis finds tooth size disproportion (OAS Reference, p196).",
            "Overall ratio = sum of mandibular 12 x 100 / sum of maxillary 12; normal 91.3% (p197).",
            "Overall ratio below 91.3%: maxillary excess = maxillary 12 - (mandibular 12 x 100 / 91.3); above: mandibular excess = mandibular 12 - (maxillary 12 x 91.3 / 100) (p197).",
            "Anterior ratio = sum of mandibular 6 x 100 / sum of maxillary 6; normal 77.2% (p197).",
            "Moyers: purpose is to evaluate space available for the erupting permanent canines and premolars (p197).",
            "Moyers predicts the combined width of 3, 4 and 5 from the sum of the four lower permanent incisors (p197).",
            "Space available: distal surface of lateral incisor to mesial surface of first permanent molar; the 75% probability level is considered reliable (p198).",
            "Radiographic method: Y1 = X1 x Y2 / X2 (p198)."
        ],
        "clinical_pearl": "In Moyers analysis read the probability chart at the 75% level and compare the predicted width of 3, 4 and 5 with the space measured from the lateral incisor to the first molar; a predicted value greater than the space means crowding is to be expected (OAS Reference, p198).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Bolton's Principle",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Describe Bolton's analysis. Add a note on mixed dentition analysis.
* **Short Notes:** (a) Bolton's overall and anterior ratio; (b) Moyers mixed dentition analysis; (c) Radiographic method of mixed dentition analysis.
* **Brief Answers:** (1) Normal overall ratio; (2) Normal anterior ratio; (3) Which teeth predict 3, 4, 5 in Moyers? (4) Which probability level is reliable? (5) Write the radiographic formula.

### Bolton's Analysis: Principle *(OAS Reference, p196)*
Tooth size is an important factor in orthodontic diagnosis and treatment planning. According to Bolton, there exists a **ratio between the mesio-distal widths of maxillary and mandibular teeth**. Many malocclusions occur as a result of abnormalities in tooth size. The Bolton's analysis helps in determining **disproportion in size between maxillary and mandibular teeth**."""
            },
            {
                "title": "2. Bolton's Analysis: Measurements, Ratios and Excess Formulas",
                "content": """### Measurements *(OAS Reference, p196-197)*
| Sum | Teeth Measured |
| :--- | :--- |
| **Sum of mandibular 12** | All teeth mesial to the mandibular second permanent molars |
| **Sum of maxillary 12** | All teeth mesial to the maxillary second permanent molars |
| **Sum of mandibular 6** | All teeth mesial to the mandibular first premolars |
| **Sum of maxillary 6** | All teeth mesial to the maxillary first premolars |

### Overall Ratio *(p197, read from the page image)*
According to Bolton, the sum of mesio-distal widths of the mandibular teeth anterior to the second permanent molars is **91.3%** of the mesio-distal width of the maxillary teeth mesial to the second molars.

**Overall ratio = sum of mandibular 12 x 100 / sum of maxillary 12**

| Finding | Meaning | Amount of Excess |
| :--- | :--- | :--- |
| Overall ratio **less than 91.3%** | **Maxillary** tooth material excess | Maxillary 12 - (Mandibular 12 x 100 / 91.3) |
| Overall ratio **more than 91.3%** | **Mandibular** tooth material excess | Mandibular 12 - (Maxillary 12 x 91.3 / 100) |

### Anterior Ratio *(p197)*
The sum of mesio-distal width of the mandibular anteriors should be **77.2%** of that of the maxillary anteriors.

**Anterior ratio = sum of mandibular 6 x 100 / sum of maxillary 6**

| Finding | Meaning | Amount of Excess |
| :--- | :--- | :--- |
| Anterior ratio **less than 77.2%** | **Maxillary anterior** excess | Maxillary 6 - (Mandibular 6 x 100 / 77.2) |
| Anterior ratio **more than 77.2%** | **Mandibular anterior** excess | Mandibular 6 - (Maxillary 6 x 77.2 / 100) |"""
            },
            {
                "title": "3. Moyers Mixed Dentition Analysis",
                "content": """> **Purpose of a mixed dentition analysis:** "The purpose of a mixed dentition analysis is to evaluate the amount of space available in the arch for the erupting permanent canines and premolars." *(OAS Reference, p197)*

**Principle** *(p197)*: the size of the unerupted permanent cuspids and premolars is predicted from the sizes of certain permanent teeth already erupted. Moyers' analysis predicts the **combined mesio-distal width of 3, 4 and 5** based on the **sum of the widths of the four lower permanent incisors**.

### Steps *(p197-198)*
1. Measure the mesio-distal widths of the **four lower incisors** and sum them.
2. Measure the **space available** for 3, 4 and 5 after incisor alignment: the distance between the **distal surface of the lateral incisor** and the **mesial surface of the first permanent molar**.
3. From the sum of the four mandibular incisors, read the expected width of the canine and first and second premolars from the **probability chart (Table 3)**; the **75% level of probability** is considered reliable.
4. Compare the predicted size of 3, 4 and 5 with the arch length available. If the **predicted value is greater than the available arch length, crowding** of teeth can be expected."""
            },
            {
                "title": "4. Table 3: Probability Tables for Predicting the Sizes of Unerupted Cuspids and Bicuspids",
                "content": """*(OAS Reference, p198, read from page images at high magnification. Column heads are the sum of the four mandibular incisors (21/12) in mm; rows are probability levels; cells are the predicted width of 3, 4 and 5 in mm.)*

### A. Mandibular Bicuspids and Cuspids - Males
""" + _moyers(_MAND_M) + """

### A. Mandibular Bicuspids and Cuspids - Females
""" + _moyers(_MAND_F) + """

### B. Maxillary Bicuspids and Cuspids - Males
""" + _moyers(_MAX_M) + """

### B. Maxillary Bicuspids and Cuspids - Females
""" + _moyers(_MAX_F) + """

**Source note (kept as printed):** in the maxillary females table the 95% value for 19.5 mm is printed "24.1", and in the mandibular females table the 25% values for 21.5 and 22 mm are both printed "19.0"; neither is corrected here *(p198)*."""
            },
            {
                "title": "5. Mixed Dentition Analysis: Radiographic Method",
                "content": """This technique uses a **radiograph as well as a study cast** to determine the width of the unerupted teeth. Radiographic measurements of unerupted teeth are by themselves **unreliable due to distortion**. The measurement of the unerupted teeth can be determined by studying the teeth that have already erupted, in a radiograph and on a cast *(OAS Reference, p198)*.

**Formula:** **Y1 = X1 x Y2 / X2**

| Symbol | Meaning |
| :--- | :--- |
| **Y1** | Width of unerupted tooth whose measurement is to be determined |
| **Y2** | Width of unerupted tooth on the radiograph |
| **X1** | Width of a tooth that has erupted, measured on the cast |
| **X2** | Width of a tooth that has erupted, measured on the radiograph |"""
            },
            {
                "title": "6. Must-Draw Diagram: Bolton Ratios and Moyers Space Analysis",
                "content": """Draw the mandibular arch with the four incisors bracketed, the space from the distal of the lateral incisor to the mesial of the first molar on each side, and a box: predicted 3+4+5 (75% level) versus space available; beside it write the Bolton overall (91.3%) and anterior (77.2%) ratio formulas. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Bolton Overall versus Anterior Ratio (OAS Reference, p197)",
                "headers": ["Feature", "Overall ratio", "Anterior ratio"],
                "rows": [
                    ["Teeth", "12 teeth mesial to second molars", "6 teeth mesial to first premolars"],
                    ["Formula", "Mandibular 12 x 100 / maxillary 12", "Mandibular 6 x 100 / maxillary 6"],
                    ["Norm", "91.3%", "77.2%"],
                    ["Below norm", "Maxillary excess: Mx 12 - (Md 12 x 100 / 91.3)", "Maxillary anterior excess: Mx 6 - (Md 6 x 100 / 77.2)"],
                    ["Above norm", "Mandibular excess: Md 12 - (Mx 12 x 91.3 / 100)", "Mandibular anterior excess: Md 6 - (Mx 6 x 77.2 / 100)"]
                ]
            },
            {
                "title": "Moyers versus Radiographic Mixed Dentition Analysis (OAS Reference, p197-198)",
                "headers": ["Feature", "Moyers", "Radiographic method"],
                "rows": [
                    ["Basis", "Sum of four lower permanent incisors and probability chart", "Radiograph plus study cast"],
                    ["Output", "Combined width of 3, 4, 5 (75% level)", "Width of each unerupted tooth"],
                    ["Formula / rule", "Predicted greater than space available: crowding", "Y1 = X1 x Y2 / X2"],
                    ["Limitation stated", "-", "Radiographic measurement alone unreliable due to distortion"]
                ]
            }
        ],
        "must_draw": "Mandibular arch for Moyers analysis (four incisors summed, space from distal of lateral incisor to mesial of first molar, predicted 3+4+5 at 75%), with Bolton's 91.3% and 77.2% ratio formulas and the radiographic formula Y1 = X1 x Y2 / X2.",
        "viva_questions": [
            "What does Bolton's analysis determine? (Answer: Disproportion in size between maxillary and mandibular teeth [p196].)",
            "Which teeth form the 'sum of 12'? (Answer: All teeth mesial to the second permanent molars [p196-197].)",
            "Which teeth form the 'sum of 6'? (Answer: All teeth mesial to the first premolars [p197].)",
            "Normal Bolton overall ratio? (Answer: 91.3% [p197].)",
            "Overall ratio below 91.3% indicates? (Answer: Maxillary tooth material excess [p197].)",
            "Formula for mandibular excess (overall)? (Answer: Mandibular 12 - (Maxillary 12 x 91.3 / 100) [p197].)",
            "Normal anterior ratio? (Answer: 77.2% [p197].)",
            "Anterior ratio above 77.2% indicates? (Answer: Mandibular anterior excess [p197].)",
            "Purpose of mixed dentition analysis? (Answer: To evaluate space available in the arch for erupting permanent canines and premolars [p197].)",
            "Which teeth does Moyers use to predict 3, 4 and 5? (Answer: The four lower permanent incisors [p197].)",
            "How is space available measured? (Answer: Distal surface of lateral incisor to mesial surface of first permanent molar [p198].)",
            "Which probability level is considered reliable? (Answer: 75% [p198].)",
            "Predicted value greater than space available means? (Answer: Crowding can be expected [p198].)",
            "Predicted mandibular 3+4+5 for a male with incisors 23 mm at 75%? (Answer: 21.9 mm [p198].)",
            "Why are radiographs alone unreliable for unerupted teeth? (Answer: Distortion [p198].)",
            "Radiographic formula? (Answer: Y1 = X1 x Y2 / X2 [p198].)"
        ]
    }
]
