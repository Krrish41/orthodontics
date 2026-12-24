# -*- coding: utf-8 -*-
"""
Orthodontics Pro - Section 3: Occlusion and Malocclusion
Chapter 10: Epidemiology of Malocclusion (OAS Reference, PDF pages 127-132)

Essay topics:
1. Epidemiology of Malocclusion: Prevalence, Ideal Index, HLD Index and TPI
2. Summary of Various Indices of Occlusion (Table 2)

Textbook headings (coverage list):
Prevalence of malocclusion -> Topic 1, section 2
Measurement of malocclusion; requirements of an ideal index -> Topic 1, sections 3-4
Handicapping Labio-Lingual Deviation Index: method, Table 1, conditions, codes -> Topic 1, sections 5-7
Orthodontic Treatment Priority Index -> Topic 1, section 8
Table 2: Master and Frankel, Malalignment Index, HLD, Occlusal Feature Index -> Topic 2, section 2
Table 2: Malocclusion Severity Estimate -> Topic 2, section 3
Table 2: Occlusal Index -> Topic 2, section 4
Table 2: Treatment Priority Index -> Topic 2, section 5
Table 2: Handicapping Malocclusion Assessment Record -> Topic 2, section 6
"""

CHAPTERS = [
    {
        "id": "occ_ch10_prevalence_hld_tpi",
        "title": "Epidemiology of Malocclusion: Prevalence, Ideal Index, HLD Index and Treatment Priority Index",
        "badge": "15-Mark Essay Model",
        "category": "Occlusion and Malocclusion",
        "reading_time": "10 min read",
        "key_points": [
            "Prevalence is estimated to be higher in developed than in developing and under-developed countries (OAS Reference, p127).",
            "India: 19.6% in Madras (Miglani et al, 1965) to 90% in Delhi (Sidhu, 1968) (p127).",
            "Disto-occlusion and Class III are much less prevalent in India than in the USA (p127).",
            "Russell defined an index; Jamison and McMillan listed seven requirements of an ideal one (p128).",
            "HLD index: Harry L. Draker, 1960; permanent dentition only; measured with a Boley gauge (p128).",
            "HLD score of 13 (tentative) and over constitutes a physical handicap (p129).",
            "TPI: Grainger, 1967; ten manifestations, seven syndromes (p130).",
            "TPI ranges: 0 - 2.5 low, 2.5 - 4.5 middle, above 4.5 high (p130)."
        ],
        "clinical_pearl": "In multiple anterior crowding measure every deviation, but enter only the most severe one on the HLD index: this gives the patient the benefit of the greatest deviation (OAS Reference, p129).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay:** Discuss the epidemiology of malocclusion. Describe the indices used to measure it.
* **Short Notes:** (a) HLD index; (b) Treatment Priority Index; (c) Requirements of an ideal orthodontic index; (d) Prevalence of malocclusion in India.
* **Brief Answers:** (1) Define an index; (2) Who developed the HLD index? (3) What score is a physical handicap? (4) Give the TPI ranges; (5) What are the three planes used in the HLD index?

### Definitions *(OAS Reference)*
> **Index (Russell):** "a numerical value describing the relative status of a population on a graduated scale with definite upper and lower limits which is designed to permit and facilitate comparison with other populations classified by the same criteria and methods." *(OAS Reference, p128)*

> **Open bite (HLD index):** "the absence of occlusal contact in the anterior region." *(OAS Reference, p129)*

> **Cleft palate (HLD index):** "This condition is described as malocclusions resulting from serious structural deformities involving growth and development of the mandible and maxilla." *(OAS Reference, p129)*"""
            },
            {
                "title": "2. Prevalence of Malocclusion",
                "content": """*(OAS Reference, p127)*

| Population | Finding |
| :--- | :--- |
| **Chinese children** (Peking University) | About **67.82%** |
| **Nigeria** (survey of 1,028 children) | **84.0%** Class I; **1.7%** Class II |
| **India, Madras** (Miglani D.C. et al, 1965) | **19.6%** |
| **India, Delhi** (Sidhu S.S., 1968) | **90%** |
| **Lebanese schoolchildren** | About **59.5%** |
| **Arab urban children**, 13 to 15 years | Class I **85%**; Class II Division 1 **8.5%**; Class II Division 2 **1.7%**; Class III **1.3%** |
| **Brazilian children** (Federal University of Rio de Janeiro) | **75.8%** |

**Molar relation in Indians**

* Low incidence of variation in molar relation, both mesial and distal.
* **Disto-occlusion** is very low in contrast to **USA** (34% in Whites, 15% in Blacks) and **Europe** (29%).
* **Class III** is much less prevalent compared to USA, Netherlands and Kenya."""
            },
            {
                "title": "3. Measurement of Malocclusion: The Difficulty",
                "content": """*(OAS Reference, p128)*

* Malocclusion and dento-facial deformity are a hazard to oral health and affect **dento-facial aesthetics, mandibular function or speech**.
* Measurement as a public health problem is extremely difficult: most treatment is undertaken for **aesthetic reasons**, and the **psychological hazard** is hard to estimate.
* Individual **perceptions** of a malocclusion problem differ widely, so **no generally accepted epidemiological index** has yet been devised."""
            },
            {
                "title": "4. Requirements of an Ideal Orthodontic Index",
                "content": """Proposed by **Jamison H.D. and McMillan R.S.** *(OAS Reference, p128)*

1. **Simple, accurate, reliable and reproducible.**
2. **Objective**, yielding **quantitative data** that may be analyzed by current statistical methods.
3. Able to differentiate between **handicapping and non-handicapping** malocclusions.
4. Examination can be performed **quickly**, by examiners even **without special instruction** in orthodontic diagnosis.
5. Lends itself to **modification** for collecting data other than prevalence, incidence and severity, e.g. frequency of malpositioning of individual teeth.
6. Usable either on **patients or on study models**.
7. Measures the **degree of handicap**, if any, and avoids classifying "malocclusion"."""
            },
            {
                "title": "5. HLD Index: Introduction and Method",
                "content": """**Handicapping Labio-Lingual Deviation Index**, by **Harry L. Draker, 1960** *(OAS Reference, p128)*

* **Purpose:** to select subjects with severe or handicapping malocclusion and dento-facial anomalies.
* Applicable only to the **permanent dentition**.
* The **first orthodontic index** designed to meet the administrative needs of program planners.
* **Basis:** three planes: **sagittal, Frankfort horizontal and orbital**.
* **Instrument:** **Boley gauge** scaled in millimeters.
* **Components:** seven. The main intention is to measure the presence or absence, and the degree, of the handicap."""
            },
            {
                "title": "6. HLD Index: The Seven Conditions",
                "content": """*(OAS Reference, p129)*

| Condition | How it is recorded |
| :--- | :--- |
| **1. Cleft palate** | Marked **X** |
| **2. Traumatic deviations** | Loss of a premaxilla segment by burns or accident, osteomyelitis or other gross pathology; marked **X** |
| **3. Overjet** | In **centric relationship**; a single protruding tooth or the whole arch; to the nearest millimeter |
| **4. Overbite** | To the nearest millimeter; **reverse overbite** also measured |
| **5. Mandibular protrusion** | From the labial of the lower incisor to the labial of the upper incisor; reverse overbite is shown under overbite |
| **6. Open bite** | **Edge to edge**, in millimeters |
| **7. Labio-lingual spread** | Total distance between the **most protruded** and the **lingually displaced** anterior; only the most severe measurement is entered |"""
            },
            {
                "title": "7. HLD Index: Scores and Codes",
                "content": """**Table 1, scoring** *(OAS Reference, p129)*

| Condition observed | HLD score |
| :--- | :--- |
| 1. Cleft palate | score 15 |
| 2. Severe traumatic deviations | score 15 |
| 3. Overjet in mm | - |
| 4. Overbite in mm | - |
| 5. Mandibular protrusion in mm | x 5 |
| 6. Open bite in mm | x 4 |
| 7. Ectopic eruption, anteriors only, each tooth | x 3 |
| 8. Anterior crowding: maxilla, mandible | - |
| **Total** | - |

* A score of **13 (tentative) and over** constitutes a **physical handicap**.
* The index is a modification of an **earlier HLD index** (before the 1960s), which used weighting factors developed by trial and error and had **nine** component conditions.

**Codes** *(p129-130)*

| Code | Meaning |
| :--- | :--- |
| **O** | Condition absent |
| **X** | Condition present |
| **M** | Mixed dentition (to be indicated if present) |
| **A** | Clinical approval |
| **D** | Clinical disapproval |

**Source note:** the text describes seven conditions ending in labio-lingual spread, while Table 1 as printed lists eight, with ectopic eruption and anterior crowding in its place. The text refers to a "Table II" for the earlier index, but the printed Table 2 is a summary of indices. Both versions are given here as printed."""
            },
            {
                "title": "8. Orthodontic Treatment Priority Index (TPI)",
                "content": """Developed by **Grainger R.M. in 1967**, as a revision of his earlier **Malocclusion Severity Estimate** *(OAS Reference, p130)*. It quantifies oral inter-relationships in terms of **seven syndromes**.

**Ten manifestations measured**

1. Bimolar relationship
2. Maxillary overjet
3. Open bite
4. Overbite
5. Tooth displacement
6. Congenitally missing teeth
7. Unerupted central incisors
8. Mandibular prognathism
9. Mandibular retrognathism
10. Posterior crossbite

**Scale:** "0 to 3", "4 to 6" and "over 6".

| Score range | Priority |
| :--- | :--- |
| **0 - 2.5** | Low |
| **2.5 - 4.5** | Middle |
| **Above 4.5** | High |

* Gives a more consistent percentage of prevalence, relative to age.
* **Uses:** guide for epidemiological surveys, instrument for **screening**, and national studies of the orthodontic needs of children."""
            },
            {
                "title": "9. Must-Draw Diagram: HLD Index and TPI",
                "content": """Draw the HLD scoring chart and the TPI scale of low, middle and high ranges. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "HLD Index versus TPI (OAS Reference, p128-130)",
                "headers": ["Feature", "HLD index", "TPI"],
                "rows": [
                    ["Author, year", "Harry L. Draker, 1960", "Grainger R.M., 1967"],
                    ["Components", "Seven conditions", "Ten manifestations, seven syndromes"],
                    ["Cut off", "13 (tentative) and over: physical handicap", "Above 4.5: high"],
                    ["Use", "Selecting severe or handicapping malocclusion", "Epidemiological surveys and screening"]
                ]
            },
            {
                "title": "Prevalence in India: Two Studies (OAS Reference, p127)",
                "headers": ["Feature", "Madras", "Delhi"],
                "rows": [
                    ["Author", "Miglani D.C. et al", "Sidhu S.S."],
                    ["Year", "1965", "1968"],
                    ["Prevalence", "19.6%", "90%"]
                ]
            }
        ],
        "must_draw": "HLD scoring chart; TPI scale with low, middle and high ranges.",
        "viva_questions": [
            "Where is malocclusion more prevalent? (Answer: In developed countries, compared to developing and under-developed ones [p127].)",
            "What is the reported range in India? (Answer: 19.6% in Madras to 90% in Delhi [p127].)",
            "How does Class III prevalence in India compare? (Answer: Much less than in USA, Netherlands and Kenya [p127].)",
            "Who defined an index? (Answer: Russell [p128].)",
            "Who listed the requirements of an ideal orthodontic index? (Answer: Jamison and McMillan [p128].)",
            "Why is there no generally accepted index? (Answer: Individual perceptions of what constitutes a malocclusion problem differ widely [p128].)",
            "Who developed the HLD index and when? (Answer: Harry L. Draker in 1960 [p128].)",
            "To which dentition does it apply? (Answer: Only the permanent dentition [p128].)",
            "Which instrument is used? (Answer: A Boley gauge scaled in millimeters [p128].)",
            "Name the three planes. (Answer: Sagittal, Frankfort horizontal and orbital [p128].)",
            "What is the score for cleft palate? (Answer: 15 [p129].)",
            "Which HLD score is a physical handicap? (Answer: 13 (tentative) and over [p129].)",
            "How is open bite defined in this index? (Answer: The absence of occlusal contact in the anterior region [p129].)",
            "Who developed the TPI? (Answer: Grainger R.M. in 1967 [p130].)",
            "What are the TPI ranges? (Answer: 0 - 2.5 low, 2.5 - 4.5 middle and above 4.5 high [p130].)",
            "From which index was the TPI developed? (Answer: The Malocclusion Severity Estimate [p130].)"
        ]
    },
    {
        "id": "occ_ch10_summary_of_indices",
        "title": "Summary of Various Indices of Occlusion",
        "badge": "Short Note Model",
        "category": "Occlusion and Malocclusion",
        "reading_time": "7 min read",
        "key_points": [
            "Master and Frankel (1951): count of teeth displaced or rotated, all or none (OAS Reference, p130).",
            "Malalignment Index, Vankirk and Pennel (1959): limits of 1.5 mm and 45 degrees (p130).",
            "HLD Index: Draker (1960) (p130).",
            "Occlusal Feature Index: Poulton and Aaronson (1961), four features (p130).",
            "Malocclusion Severity Estimate: Grainger (1960-61), seven measurements, six syndromes (p131).",
            "Occlusal Index: Summers (1966), nine measurements, seven syndromes, separate forms for each dentition (p131).",
            "Treatment Priority Index: Grainger (1967), eleven measurements, seven syndromes (p131-132).",
            "Handicapping Malocclusion Assessment Record: Salzmann (1968), three parts (p132)."
        ],
        "clinical_pearl": "In Salzmann's record the third part, the dento-facial deformities, can only be assessed on live patients, not on study models (the contrast with models is extra) (OAS Reference, p132).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers Available)
* **Long Essay:** Enumerate the indices of malocclusion and describe any two (with the previous topic).
* **Short Notes:** (a) Occlusal Index of Summers; (b) Malalignment Index; (c) Handicapping Malocclusion Assessment Record; (d) Malocclusion Severity Estimate.
* **Brief Answers:** (1) Features measured in the Occlusal Feature Index; (2) Limits used in the Malalignment Index; (3) Name the three parts of Salzmann's record; (4) Author and year of the Occlusal Index.

**Note:** the source gives no separate definitions for these indices; Table 2 states what each one measures."""
            },
            {
                "title": "2. Early Indices, 1951 to 1961",
                "content": """*(OAS Reference, p130, Table 2)*

| Index | What is measured |
| :--- | :--- |
| **Master and Frankel (1951)** | Count the number of teeth displaced or rotated. Assessment is **qualitative (all or none)** |
| **Malalignment Index**, Vankirk and Pennel (1959) | Tooth displacement and rotation, defined **quantitatively**: displacement < 1.5 mm or > 1.5 mm; rotation < 45 degrees or > 45 degrees |
| **Handicapping Labio-Lingual Deviation Index**, Draker (1960) | Cleft palate (all or none), traumatic deviations (all or none), overjet, overbite, mandibular protrusion, anterior open bite and labio-lingual spread (tooth displacement), all in mm |
| **Occlusal Feature Index**, Poulton and Aaronson (1961) | Lower anterior crowding, cuspal interdigitation, vertical overbite, horizontal overjet |"""
            },
            {
                "title": "3. Malocclusion Severity Estimate: Grainger (1960-61)",
                "content": """Occlusion features measured and scored according to defined criteria *(OAS Reference, p131)*.

**Seven weighted and defined measurements**

1. Overjet
2. Overbite
3. Anterior open bite
4. Congenitally missing maxillary incisors
5. First permanent molar relationship
6. Posterior crossbite
7. Tooth displacement (actual and potential)

**Six malocclusion syndromes**

1. Positive overjet and anterior open bite.
2. Positive overjet, positive overbite, distal molar relationship and posterior crossbite with maxillary teeth **buccal** to mandibular teeth.
3. Negative overjet, mesial molar relationship, and posterior crossbite with maxillary teeth **lingual** to mandibular teeth.
4. Congenitally missing maxillary incisors.
5. Tooth displacement.
6. Potential tooth displacement."""
            },
            {
                "title": "4. Occlusal Index: Summers (1966)",
                "content": """**Nine weighted and defined measurements** *(OAS Reference, p131)*

1. Molar relation
2. Overbite
3. Overjet
4. Posterior crossbite
5. Posterior open bite
6. Tooth displacement
7. Midline relation
8. Maxillary median diastema
9. Congenitally missing maxillary incisors

**Seven malocclusion syndromes**

1. Overjet and open bite.
2. Distal molar relation, overjet, overbite, posterior crossbite, midline diastema and midline deviation.
3. Congenitally missing maxillary incisors.
4. Tooth displacement (actual and potential).
5. Posterior open bite.
6. Mesial molar relation, overjet, overbite, posterior crossbite, midline diastema and midline deviation.
7. Mesial molar relation, mixed dentition analysis (potential tooth displacement), and tooth displacement.

**Different scoring schemes and forms** are used for the deciduous, mixed and permanent dentition."""
            },
            {
                "title": "5. Treatment Priority Index: Grainger (1967)",
                "content": """**Eleven weighted and defined measurements** *(OAS Reference, p131-132)*

1. Upper anterior segment overjet
2. Lower anterior segment overjet
3. Overbite of upper anterior lower anterior (as printed)
4. Anterior open bite
5. Congenital absence of incisors
6. Distal molar relation
7. Mesial molar relation
8. Posterior crossbite (maxillary teeth **buccal** to normal)
9. Posterior crossbite (maxillary teeth **lingual** to normal)
10. Tooth displacement
11. Gross anomalies

**Seven malocclusion syndromes** *(p132)*

1. Maxillary expansion syndrome
2. Overbite
3. Retrognathism
4. Open bite
5. Prognathism
6. Maxillary collapse syndrome
7. Congenitally missing incisors

**Source note:** the text on p130 gives **10** manifestations for this index, and Table 2 gives **11** measurements. **Answer: ten manifestations.**"""
            },
            {
                "title": "6. Handicapping Malocclusion Assessment Record: Salzmann (1968)",
                "content": """**Weighted measurements in three parts** *(OAS Reference, p132)*

| Part | Contents |
| :--- | :--- |
| **1. Intra-arch deviation** | Missing teeth, crowding, rotation, spacing |
| **2. Interarch deviation** | Overjet, overbite, crossbite, open bite, mesiodistal deviation |
| **3. Six handicapping dento-facial deformities** | Listed below; can only be assessed on **live patients** |

**The six deformities**

1. Facial and oral clefts
2. Lower lip palatal to maxillary incisors
3. Occlusal interference
4. Functional jaw limitation
5. Facial asymmetry
6. Speech impairment"""
            },
            {
                "title": "7. Must-Draw Diagram: Timeline of Indices",
                "content": """Draw a timeline from 1951 to 1968 with the author and index at each year. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Weighted Indices Compared (OAS Reference, p131-132)",
                "headers": ["Index", "Author, year", "Measurements", "Syndromes"],
                "rows": [
                    ["Malocclusion Severity Estimate", "Grainger, 1960-61", "Seven", "Six"],
                    ["Occlusal Index", "Summers, 1966", "Nine", "Seven"],
                    ["Treatment Priority Index", "Grainger, 1967", "Eleven", "Seven"]
                ]
            },
            {
                "title": "Master and Frankel versus Malalignment Index (OAS Reference, p130)",
                "headers": ["Feature", "Master and Frankel (1951)", "Vankirk and Pennel (1959)"],
                "rows": [
                    ["Measures", "Teeth displaced or rotated", "Tooth displacement and rotation"],
                    ["Method", "Qualitative, all or none", "Quantitative: 1.5 mm and 45 degrees"]
                ]
            }
        ],
        "must_draw": "Timeline of the indices of occlusion, 1951 to 1968.",
        "viva_questions": [
            "Which is the earliest index in the summary? (Answer: Master and Frankel, 1951 [p130].)",
            "How did it assess displacement? (Answer: Qualitatively, all or none [p130].)",
            "Who gave the Malalignment Index? (Answer: Vankirk and Pennel in 1959 [p130].)",
            "What limits does it use? (Answer: 1.5 mm for displacement and 45 degrees for rotation [p130].)",
            "What does the Occlusal Feature Index measure? (Answer: Lower anterior crowding, cuspal interdigitation, vertical overbite and horizontal overjet [p130].)",
            "Who gave the Occlusal Feature Index? (Answer: Poulton and Aaronson in 1961 [p130].)",
            "Who gave the Malocclusion Severity Estimate? (Answer: Grainger, 1960-61 [p131].)",
            "How many syndromes does it define? (Answer: Six [p131].)",
            "Who gave the Occlusal Index? (Answer: Summers in 1966 [p131].)",
            "What is special about its forms? (Answer: Different scoring schemes for the deciduous, mixed and permanent dentition [p131].)",
            "How many measurements are listed for the Treatment Priority Index in Table 2? (Answer: Eleven; the text gives ten manifestations [p130-132].)",
            "Who gave the Handicapping Malocclusion Assessment Record? (Answer: Salzmann in 1968 [p132].)",
            "Name its three parts. (Answer: Intra-arch deviation, interarch deviation and six handicapping dento-facial deformities [p132].)",
            "Which part needs a live patient? (Answer: The dento-facial deformities [p132].)"
        ]
    }
]
