# -*- coding: utf-8 -*-
"""
Orthodontics Pro - Section 4: Diagnosis
Chapter 12: Cephalometrics (OAS Reference, PDF pages 161-178)

Essay topics:
1. Cephalometrics: History, Types of Cephalograms, Applications, Cephalostat and Errors
2. Cephalometric Landmarks, Lines and Planes
3. Downs Analysis
4. Steiner Analysis, Tweed Analysis and the Wits Appraisal

Textbook headings (coverage list):
Introduction: artistic standards, craniometry, Roentgen 1895, Paccini 1922, Broadbent and Hofrath 1931,
cephalostat, term cephalometrics -> Topic 1, section 1
Types of cephalograms (lateral, frontal) -> Topic 1, section 2
Applications of cephalometrics (a to f) -> Topic 1, section 3
Cephalostat: ear rods, orbital pointer, forehead clamp, 5 feet source to mid-sagittal plane -> Topic 1, section 4
Errors in cephalometry; Table 4 sources of errors (projection, measuring system, landmark identification) -> Topic 1, section 5
Cephalometric landmarks: anatomic and derived; requirements a to c; hard and soft tissue -> Topic 2, sections 1 and 2
Landmark definitions (nasion to subnasale, Fig 3 key) -> Topic 2, section 3
Lines and planes: horizontal planes (SN, FH, occlusal, palatal, mandibular a to c, basion-nasion, Bolton's) -> Topic 2, section 4
Vertical planes (A-Pog line, facial plane, facial axis, E plane) -> Topic 2, section 4
Downs analysis: sample, 10 parameters -> Topic 3, section 1
Downs skeletal parameters (facial angle, convexity, A-B plane, mandibular plane, Y axis) -> Topic 3, section 2
Downs dental parameters (cant of occlusal plane, inter-incisal, incisor occlusal plane, incisor mandibular plane,
upper incisor to A-Pog) -> Topic 3, section 3
Table 1 Downs norms -> Topic 3, section 4
Steiner analysis: skeletal, dental, soft tissue (S line); Table 2 -> Topic 4, sections 1 to 3
Tweed analysis: diagnostic triangle, FMPA, IMPA, FMIA; Tweed norms table -> Topic 4, section 4
Wits appraisal -> Topic 4, section 5
References -> not clinical content (list of sources only)
"""

CHAPTERS = [
    {
        "id": "dx_ch12_cephalometrics_intro_errors",
        "title": "Cephalometrics: History, Types of Cephalograms, Applications, Cephalostat and Errors",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis",
        "reading_time": "10 min read",
        "key_points": [
            "Craniometry - measurement of cranio-facial dimensions of skulls of dead persons - was the forerunner of cephalometry; it was not practical in the living because of the soft tissue envelop (OAS Reference, p161).",
            "Roentgen discovered X-rays in 1895; Paccini (1922) standardized head images with the subject 2 meters from the X-ray tube (p161).",
            "In 1931 Broadbent (U.S.A.) and Hofrath (Germany) simultaneously presented a standardized cephalometric technique with a high powered X-ray machine and a head holder called the cephalostat (p161).",
            "Two types of cephalograms: lateral (lateral view of the skull) and frontal (antero-posterior view) (p161).",
            "Cephalostat: two ear rods (no horizontal movement), orbital pointer on the lower border of the left orbit (vertical stabilization), forehead clamp above the nasal bridge (p162-163).",
            "X-ray source to mid-sagittal plane distance is fixed at 5 feet (152.4 cm) so serial radiographs can be compared (p163).",
            "Table 4 groups errors as radiographic projection errors, errors within the measuring system, and errors in landmark identification (p177).",
            "Magnification is minimized by a long focus-object and short object-film distance and by angular rather than linear measurements (p177)."
        ],
        "clinical_pearl": "For a patient followed with serial cephalograms, have the same person identify and trace every film: variation in landmark identification between operators is itself a source of error (OAS Reference, p177).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & History",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** What is cephalometrics? Describe the cephalostat, the applications of cephalometrics in orthodontics and the sources of error in cephalometry.
* **Short Notes:** (a) Cephalostat; (b) Applications of cephalometrics; (c) Errors in cephalometry and how to minimize them; (d) History of cephalometrics.
* **Brief Answers:** (1) Who introduced the cephalostat and when? (2) What is the source to mid-sagittal plane distance? (3) Name the two types of cephalograms; (4) What is craniometry? (5) How is magnification error minimized?

### Definitions (Verbatim) *(OAS Reference, p161)*
> **Cephalometrics:** "The term cephalometrics is used to describe the analysis and measurements made on the cephalometric radiographs." *(OAS Reference, p161)*

> **Craniometry:** "Craniometry involved measurements of cranio-facial dimensions of skulls of dead persons." *(OAS Reference, p161)*

### History *(OAS Reference, p161)*
* The assessment of cranio-facial structures forms a part of orthodontic diagnosis. The earliest method used to assess facial proportions was by **artistic standards** with harmony, symmetry and beauty as key points.
* **Craniometry** can be said to be the forerunner of cephalometry. It was not practical in living individuals due to the soft tissue envelop, which made direct measurements difficult and far less reliable.
* **1895 - Roentgen:** discovery of X-rays revolutionized dentistry; it provided a method of obtaining the inner cranio-facial measurements with quite a bit of accuracy and reproducibility.
* **1922 - Paccini:** standardized the radiographic head images by positioning the subjects against a film cassette at a distance of **2 meters** from the X-ray tube.
* **1931 - Broadbent in U.S.A. and Hofrath in Germany** (printed "Boardbent") simultaneously presented a standardized cephalometric technique using a high powered X-ray machine and a head holder called **Cephalostat**."""
            },
            {
                "title": "2. Classification: Types of Cephalograms",
                "content": """Cephalograms can be of two types *(OAS Reference, p161-162, Fig 1)*:

| Type | View | Note |
| :--- | :--- | :--- |
| **a. Lateral cephalogram** | Lateral view of the skull | Taken with the head in a standardized reproducible position at a specified distance from the source of the X-ray. |
| **b. Frontal cephalogram** | Antero-posterior view of the skull | - |"""
            },
            {
                "title": "3. Applications of Cephalometrics in Orthodontics",
                "content": """Cephalometrics has established itself as one of the **pillars of comprehensive orthodontic diagnosis**. It is also a valuable tool in treatment planning and follow up of patients undergoing orthodontic treatment *(OAS Reference, p162)*.

| No. | Application *(p162)* |
| :--- | :--- |
| a | Helps in orthodontic diagnosis by enabling the study of **skeletal, dental and soft tissue** structures of the cranio-facial region. |
| b | Helps in **classification** of the skeletal and dental abnormalities and also helps in establishing **facial type**. |
| c | Helps in **planning treatment** for an individual. |
| d | Helps in **evaluation of treatment results** by quantifying the changes brought about by treatment. |
| e | Helps in **predicting** the growth related changes and changes associated with surgical treatment. |
| f | A valuable aid in **research** work involving the cranio-dento facial region. |"""
            },
            {
                "title": "4. Equipment: The Cephalostat and Standardization",
                "content": """The cephalometric radiographs are taken using an apparatus that consists of an **X-ray source** and a **head holding device called cephalostat** *(OAS Reference, p162-163, Fig 2)*.

| Component | What It Is | Why It Matters |
| :--- | :--- | :--- |
| **Two ear rods** | Rods placed in the ears *(p162)* | Prevent movement of the head in the **horizontal plane**. |
| **Orbital pointer** | Contacts the **lower border of the left orbit** *(p162-163)* | Brings about **vertical stabilization** of the head. |
| **Forehead clamp** | Positioned above the region of the nasal bridge *(p163)* | Supports the upper part of the face. |
| **Source to mid-sagittal plane distance** | Fixed at **5 feet (152.4 cm)** *(p163)* | Constant head position and source-film distance standardize the radiographs so that **serial radiographs can be compared**. |"""
            },
            {
                "title": "5. Errors in Cephalometry (Table 4)",
                "content": """A number of possible errors may creep in during cephalometry as it involves a number of steps such as obtaining a good radiograph, use of geometric constructions, and analysis and interpretation of the values obtained without any observer bias. Although conventional cephalometry may be associated with a number of sources of errors, it still offers **vital information** for the orthodontist in diagnosis and treatment planning *(OAS Reference, p178)*.

### Table 4: Sources of Errors in Cephalometry *(OAS Reference, p177, read from the page image)*
| Error | Cause of Error | How to Minimize the Error |
| :--- | :--- | :--- |
| **1A. Radiographic projection - Magnification:** a certain amount of enlargement is seen in cephalometric radiographs | X-ray beams are not parallel with all points of the object | Long focus-object distance and short object-film distance; use angular rather than linear measurements |
| **1B. Radiographic projection - Distortions:** the head being 3 dimensional causes different magnifications at different depths of field | Landmarks and structures not in the mid-sagittal plane are usually bilateral and may cause dual images | Record the midpoint of the two images |
| 1B (continued) | Rotation of the patient's head in any plane of space in the cephalostat may produce linear and angular distortions | Standardized head orientation using ear rods, orbital pointer and forehead rest |
| **2. Errors within the measuring system:** errors in measurement of the linear and angular measurements | Human error may creep in during tracing and measurements | Computerized plotters and digitizers to digitize landmarks and carry out measurements - more accurate and consistent |
| **3A. Landmark identification - Quality of radiographic image** | Poor definition due to fast films and intensifying screens (although radiation dose is reduced) | Use recommended films |
| 3A (continued) | Movements of the object, tube or film cause motion blur | Stabilize object, tube and film; increasing the current reduces exposure time and so motion blur |
| 3A (continued) | Blurring from scattered radiation that fogs the film | Use of grids |
| 3A (continued) | Poor contrast makes differentiation of adjacent structures difficult | Good films and adequate kV level; **too high kV results in poor contrast** |
| **3B. Precision of landmark definition and reproducibility of location** | Landmark not defined accurately causes confusion in identification | Landmarks accurately defined; follow special conditions needed to identify certain landmarks |
| 3B (continued) | Certain landmarks are difficult to identify, **such as porion** | Good quality radiography; average values from multiple identifications of the same landmark |
| **3C. Operator bias** | Variation in landmark identification between operators | Same person should identify and trace in patients under serial cephalometric study |
| 3C (continued) | Operator's expectations can bias the values | Randomize the recorded measurements; adopt a **double blind** study pattern |"""
            },
            {
                "title": "6. Must-Draw Diagram: Cephalostat Set-up",
                "content": """Draw the X-ray source on one side, the patient's head held by ear rods, the orbital pointer at the lower border of the left orbit and the forehead clamp above the nasal bridge, with the film cassette on the other side; mark the source to mid-sagittal plane distance as 5 feet (152.4 cm). View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Lateral versus Frontal Cephalogram (OAS Reference, p161)",
                "headers": ["Feature", "Lateral", "Frontal"],
                "rows": [
                    ["View", "Lateral view of the skull", "Antero-posterior view of the skull"],
                    ["Figure", "Fig 1 (A)", "Fig 1 (B)"]
                ]
            },
            {
                "title": "Craniometry versus Cephalometry (OAS Reference, p161)",
                "headers": ["Feature", "Craniometry", "Cephalometry"],
                "rows": [
                    ["Subject", "Skulls of dead persons", "Living individuals, by radiograph"],
                    ["Limitation", "Soft tissue envelop makes direct measurement in the living difficult and unreliable", "Errors of projection, measurement and landmark identification (Table 4)"],
                    ["Reproducibility", "-", "Standardized by cephalostat and fixed 5 feet distance"]
                ]
            }
        ],
        "must_draw": "Cephalostat set-up: X-ray source, ear rods, orbital pointer at the lower border of the left orbit, forehead clamp, film cassette, and the 5 feet (152.4 cm) source to mid-sagittal plane distance.",
        "viva_questions": [
            "Define cephalometrics. (Answer: The term used to describe the analysis and measurements made on the cephalometric radiographs [p161].)",
            "What is craniometry? (Answer: Measurements of cranio-facial dimensions of skulls of dead persons; the forerunner of cephalometry [p161].)",
            "Why was craniometry not practical in living individuals? (Answer: The soft tissue envelop made direct measurements difficult and far less reliable [p161].)",
            "Who discovered X-rays and when? (Answer: Roentgen, 1895 [p161].)",
            "What did Paccini do in 1922? (Answer: Standardized head images by placing the subject against a film cassette 2 meters from the X-ray tube [p161].)",
            "Who introduced the cephalostat? (Answer: Broadbent in U.S.A. and Hofrath in Germany, simultaneously, in 1931 [p161].)",
            "Name the two types of cephalograms. (Answer: Lateral and frontal (antero-posterior) [p161].)",
            "What prevents horizontal head movement in the cephalostat? (Answer: The two ear rods [p162].)",
            "Which orbit does the orbital pointer contact? (Answer: The lower border of the left orbit [p162-163].)",
            "What is the source to mid-sagittal plane distance? (Answer: 5 feet, 152.4 cm [p163].)",
            "How is magnification error minimized? (Answer: Long focus-object distance, short object-film distance, and angular rather than linear measurements [p177].)",
            "How is the error from bilateral dual images overcome? (Answer: By recording the midpoint of the two images [p177].)",
            "Give a landmark that is difficult to identify. (Answer: Porion [p177].)",
            "What is the effect of too high kV? (Answer: Poor contrast [p177].)",
            "How is operator expectation bias overcome? (Answer: By randomizing the recorded measurements and a double blind study pattern [p177].)"
        ]
    },
    {
        "id": "dx_ch12_landmarks_planes",
        "title": "Cephalometric Landmarks, Lines and Planes",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis",
        "reading_time": "11 min read",
        "key_points": [
            "Landmarks are of two types: anatomic (actual anatomic structures of the skull) and derived (obtained secondarily from anatomic structures in a cephalogram) (OAS Reference, p163).",
            "Requirements: easily seen in a radiograph; uniform in outline and reproducible; permit valid quantitative measurements of lines and angles (p163, p165).",
            "Landmarks are also classified as hard tissue and soft tissue landmarks (p165).",
            "Point A is subspinale, point B is supramentale and prosthion is supradentale (p165-166).",
            "Sella, gonion and gnathion are constructed points (p165-166).",
            "SN plane represents the anterior cranial base; basion-nasion plane represents the cranial base (p166-167).",
            "Mandibular plane: tangent to the lower border (Tweed), gonion-gnathion (Steiner), gonion-menton (Downs) (p167).",
            "E plane (esthetic plane) joins the most anterior points of the soft tissue nose and soft tissue chin (p167)."
        ],
        "clinical_pearl": "Several mandibular planes exist, so always state which one an analysis uses before quoting a norm: Steiner's 32 degrees is to Go-Gn from SN, Downs' 21.9 degrees and Tweed's 25 degrees are to the Frankfort plane (OAS Reference, p167, p169, p172, p176).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Definitions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Classify cephalometric landmarks. Define the important hard and soft tissue landmarks and the lines and planes used in cephalometrics.
* **Short Notes:** (a) Requirements of a cephalometric landmark; (b) Point A and point B; (c) Frankfort horizontal plane; (d) Mandibular planes used in different analyses; (e) E plane.
* **Brief Answers:** (1) Define nasion; (2) What is sella and why is it a constructed point? (3) Define gnathion; (4) What does SN plane represent? (5) What is the Broadbent registration point?

### Definitions (Verbatim) *(OAS Reference, p163)*
> **Anatomic landmarks:** "These landmarks represent actual anatomic structures of the skull." *(OAS Reference, p163)*

> **Derived landmarks:** "These are landmarks that have been obtained secondarily from anatomic structures in a cephalogram." *(OAS Reference, p163)*

Cephalometrics makes use of certain landmarks or points on the skull which are used for quantitative analysis and measurements *(p163)*. Lines or planes are obtained by connecting two landmarks *(p166)*."""
            },
            {
                "title": "2. Classification of Landmarks and Their Requirements",
                "content": """### Classification *(OAS Reference, p163, p165)*
1. By origin: **anatomic** landmarks and **derived** landmarks.
2. By tissue: **hard tissue** and **soft tissue** landmarks.

### Requirements of a Cephalometric Landmark *(OAS Reference, p163, p165)*
* a. It should be easily seen in a radiograph.
* b. It should be uniform in outline and should be reproducible.
* c. The landmarks should permit valid quantitative measurements of lines and angles projected from them.

### Fig 3 Key (Lateral Cephalometric Landmarks) *(p165)*
N - Nasion, S - Sella, O - Orbitale, ANS - Anterior nasal spine, PNS - Posterior nasal spine, A - Point A, B - Point B, Pog - Pogonion, Gn - Gnathion, Me - Menton, Go - Gonion, Ba - Basion, Bo - Bolton's point, Ar - Articulare, P - Porion, PTM - Ptm point."""
            },
            {
                "title": "3. Landmarks: Definition and Significance",
                "content": """Each landmark is quoted as printed *(OAS Reference, p165-166, read from the page images)*.

### Cranial and Cranial Base Landmarks
| Landmark | Definition (verbatim) | Why It Matters |
| :--- | :--- | :--- |
| **Nasion (N)** | "The most anterior point midway between the frontal and nasal bones on the fronto-nasal suture." *(p165)* | Anterior end of SN, facial plane and basion-nasion plane. |
| **Sella (S)** | "The point representing the midpoint of the pituitary fossa or sella turcica. It is a constructed point in the mid-sagittal plane." *(p165)* | Posterior end of SN (anterior cranial base); with gnathion forms the Y axis. |
| **Orbitale (O)** | "The lowest point on the inferior bony margin of the orbit." *(p165)* | Anterior point of the Frankfort horizontal plane. |
| **Porion (P)** | "The highest bony point on the upper margin of external auditory meatus." *(p165)* | Posterior point of FH; a landmark difficult to identify *(p177)*. |
| **Basion (Ba)** | "It is the median point of the anterior margin of the foramen magnum." *(p165)* | Basion-nasion plane (cranial base). |
| **Bolton point (Bo)** | "The highest point at the post condylar notch of the occipital bone." *(p165-166)* | Bolton's plane. |
| **Broadbent registration point** | "It is the midpoint of the perpendicular from the center of sella tursica to the Bolton plane." *(p166)* | Registration point (derived). |
| **Articulare (Ar)** | "A point at the junction of the posterior border of ramus and the inferior border of the basilar part of the occipital bone." *(p166)* | Ramus and cranial base junction. |
| **Condylion** | "The most superior point on the head of the condyle." *(p166)* | Top of the condyle. |
| **Glabella** | "It is the most prominent point of the forehead in the mid-sagittal plane." *(p166)* | Soft tissue / forehead reference. |

### Maxillary Landmarks
| Landmark | Definition (verbatim) | Why It Matters |
| :--- | :--- | :--- |
| **Point A (subspinale)** | "It is the deepest point in the midline between the anterior nasal spine and alveolar crest between the two central incisors. It is also called subspinale." *(p165)* | Antero-posterior position of maxillary base (SNA, ANB, A-Pog line, Wits AO). |
| **Anterior nasal spine (ANS)** | "It is the anterior tip of the sharp bony process of the maxilla in the midline of the lower margin of anterior nasal opening." *(p166)* | Anterior end of palatal plane. |
| **Posterior nasal spine (PNS)** | "The intersection of a continuation of the anterior wall of the pterygo-palatine fossa and the floor of the nose, marking the distal limit of the maxilla." *(p166)* | Posterior end of palatal plane. |
| **Prosthion (supradentale)** | "The lowest and most anterior point on the alveolar bone in the midline, between the upper central incisors. It is also called supradentale." *(p166)* | Upper alveolar crest. |
| **Key ridge** | "The lower most point on the contour of the anterior wall of the infra-temporal fossa." *(p166)* | Zygomatic buttress reference. |
| **Ptm point** | "It is the intersection of the inferior border of the foraman rotundum with the posterior wall of the pterygo-maxillary fissure." *(p166)* | Origin of the facial axis (Ptm to gnathion). |

### Mandibular Landmarks
| Landmark | Definition (verbatim) | Why It Matters |
| :--- | :--- | :--- |
| **Point B (supramentale)** | "It is the deepest point in the midline between the alveolar crest of mandible and the mental process. It is also called supramentale." *(p165)* | Antero-posterior position of mandibular base (SNB, ANB, Wits BO). |
| **Infradentale** | "The highest and most anterior point on the alveolar process, in the median plane between the mandibular central incisors." *(p166)* | Lower alveolar crest. |
| **Pogonion (Pog)** | "It is the most anterior point of the bony chin in the median plane." *(p166)* | Facial plane (N-Pog), A-Pog line. |
| **Menton (Me)** | "It is the most inferior midline point on the mandibular symphysis." *(p166)* | Downs' mandibular plane (Go-Me). |
| **Gnathion (Gn)** | "It is the most antero-inferior point on the symphysis of the chin. It is constructed by intersecting a line drawn perpendicular to the line connecting menton and pogonion." *(p166)* | Y axis (S-Gn), Steiner's mandibular plane (Go-Gn), facial axis. |
| **Gonion (Go)** | "It is a constructed point at the junction of ramal plane and the mandibular plane." *(p166)* | Posterior end of mandibular planes. |

### Soft Tissue Landmarks
| Landmark | Definition (verbatim) | Why It Matters |
| :--- | :--- | :--- |
| **Chelion** | "It is the lateral terminus of the oral slit on the outer corner of the mouth." *(p166)* | Corner of mouth. |
| **Subnasale** | "The point where the lowest border of the nose meets the outer contour of the upper lip." *(p166)* | Junction of nose and upper lip. |"""
            },
            {
                "title": "4. Lines and Planes",
                "content": """Lines or planes are obtained by connecting two landmarks; based on their orientation they are classified into **horizontal** and **vertical** planes *(OAS Reference, p166, Fig 4)*.

### Horizontal Planes *(p166-167)*
| Plane | Definition (as printed) | Significance |
| :--- | :--- | :--- |
| **S.N. plane** | The cranial line between the center of sella turcica (sella) and the anterior point of the fronto-nasal suture (nasion). | Represents the **anterior cranial base**; reference for SNA, SNB and Steiner angles. |
| **Frankfort horizontal plane** | Connects the lowest point of the orbit (orbitale) and the superior point of the external auditory meatus (porion). | Reference for Downs and Tweed angles. |
| **Occlusal plane** | A denture plane bisecting the posterior occlusion of the permanent molars and premolars (or deciduous molars in mixed dentition) and extends anteriorly. | Downs cant; Steiner occlusal plane angle; Wits. |
| **Palatal plane** | A line linking the anterior nasal spine of the maxilla and the posterior nasal spine of the palatine bone. | ANS-PNS. |
| **Mandibular plane** | Several are used, based on the analysis being done: (a) tangent to the lower border of the mandible (**Tweed**); (b) a line connecting gonion and gnathion (**Steiner**); (c) a line connecting gonion and menton (**Downs**). | Mandibular plane angles. |
| **Basion-Nasion plane** | A line connecting basion and nasion. | Represents the **cranial base**. |
| **Bolton's plane** | Connects the Bolton's points posterior to the occipital condyles and nasion. | Broadbent registration point. |

### Vertical Planes *(p167)*
| Plane | Definition (as printed) |
| :--- | :--- |
| **A-Pog line** | A line from point A on the maxilla to pogonion on the mandible. |
| **Facial plane (N-Pog)** | A line from the anterior point of the fronto-nasal suture (nasion) to the most anterior point of the mandible (pogonion). |
| **Facial axis** | A line from Ptm point to cephalometric gnathion. |
| **E plane (esthetic plane)** | A line between the most anterior point of the soft tissue nose and soft tissue chin. |

*Note:* Fig 4 shows (A) SN, (B) FH, (C) palatal, (D) occlusal, (E) mandibular, (F) basion-nasion, (G) esthetic, (H) A-pogonion, (I) facial plane and (J) facial axis *(p167-168)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Lateral Cephalometric Tracing",
                "content": """Draw an outline lateral tracing and mark S, N, O, P, Ba, ANS, PNS, A, B, Pog, Gn, Me, Go and Ar; then draw SN, FH, palatal, occlusal and mandibular planes, the facial plane N-Pog and the E plane. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Mandibular Planes by Analysis (OAS Reference, p167)",
                "headers": ["Analysis", "Mandibular plane", "Angle measured to"],
                "rows": [
                    ["Tweed", "Tangent to the lower border of the mandible", "FH (FMPA 25 deg)"],
                    ["Steiner", "Gonion to gnathion", "SN (32 deg)"],
                    ["Downs", "Gonion to menton (as printed)", "FH (21.9 deg)"]
                ]
            },
            {
                "title": "Point A versus Point B (OAS Reference, p165)",
                "headers": ["Feature", "Point A", "Point B"],
                "rows": [
                    ["Synonym", "Subspinale", "Supramentale"],
                    ["Between", "Anterior nasal spine and alveolar crest between the two central incisors", "Alveolar crest of mandible and the mental process"],
                    ["Use", "SNA; ANB; AO in Wits", "SNB; ANB; BO in Wits"]
                ]
            },
            {
                "title": "Anatomic versus Derived Landmarks (OAS Reference, p163)",
                "headers": ["Feature", "Anatomic", "Derived"],
                "rows": [
                    ["Basis", "Actual anatomic structures of the skull", "Obtained secondarily from anatomic structures in a cephalogram"],
                    ["Examples", "The text gives no list (extra: points defined on bony structures, such as nasion, orbitale, porion)", "The text gives no list; sella, gonion and gnathion are described as constructed points (p165-166)"]
                ]
            }
        ],
        "must_draw": "Lateral cephalometric tracing with S, N, O, P, Ba, ANS, PNS, A, B, Pog, Gn, Me, Go, Ar and the SN, FH, palatal, occlusal, mandibular, facial (N-Pog) and E planes.",
        "viva_questions": [
            "What are the two types of cephalometric landmarks by origin? (Answer: Anatomic and derived [p163].)",
            "State the requirements of a cephalometric landmark. (Answer: Easily seen; uniform in outline and reproducible; permit valid quantitative measurements of lines and angles [p163, p165].)",
            "Define nasion. (Answer: The most anterior point midway between the frontal and nasal bones on the fronto-nasal suture [p165].)",
            "Define sella. (Answer: The midpoint of the pituitary fossa or sella turcica; a constructed point in the mid-sagittal plane [p165].)",
            "Define orbitale and porion. (Answer: Lowest point on the inferior bony margin of the orbit; highest bony point on the upper margin of the external auditory meatus [p165].)",
            "Another name for point A? (Answer: Subspinale [p165].)",
            "Another name for point B? (Answer: Supramentale [p165].)",
            "Define basion. (Answer: Median point of the anterior margin of the foramen magnum [p165].)",
            "How is gnathion constructed? (Answer: By intersecting a line drawn perpendicular to the line connecting menton and pogonion [p166].)",
            "What is gonion? (Answer: A constructed point at the junction of the ramal plane and the mandibular plane [p166].)",
            "Another name for prosthion? (Answer: Supradentale [p166].)",
            "What does PNS mark? (Answer: The distal limit of the maxilla [p166].)",
            "Define Ptm point. (Answer: Intersection of the inferior border of the foramen rotundum with the posterior wall of the pterygo-maxillary fissure [p166].)",
            "What is the Broadbent registration point? (Answer: Midpoint of the perpendicular from the center of sella turcica to the Bolton plane [p166].)",
            "What does the SN plane represent? (Answer: The anterior cranial base [p166].)",
            "Which mandibular plane does Steiner use? (Answer: Gonion to gnathion [p167].)",
            "What is the facial axis? (Answer: A line from Ptm point to cephalometric gnathion [p167].)",
            "What is the E plane? (Answer: Line between the most anterior points of the soft tissue nose and soft tissue chin [p167].)"
        ]
    },
    {
        "id": "dx_ch12_downs_analysis",
        "title": "Downs Analysis",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis",
        "reading_time": "9 min read",
        "key_points": [
            "Downs based his findings on 20 Caucasian individuals of 12-17 years age group belonging to both sexes (OAS Reference, p169).",
            "Ten parameters: five skeletal and five dental (p169).",
            "Skeletal: facial angle 87.8 deg (82-95); angle of convexity 0 deg (-8.5 to 10); A-B plane angle -4.6 deg (-9 to 0); mandibular plane angle 21.9 deg (17-28); Y axis 59 deg in text, 59.4 deg in Table 1 (53-66) (p169, p172).",
            "Dental: cant of occlusal plane 9.3 deg (1.5-14); inter-incisal 135.4 deg (130-150.5); incisor occlusal plane 14.5 deg (3.5-20); incisor mandibular plane 1.4 deg (range -8.5 to 7 in text, -8.7 to 7 in Table 1); upper incisor to A-Pog 2.7 mm (-1 to 5) (p169-172).",
            "Facial angle increases in skeletal Class III with prominent chin and decreases in skeletal Class II (p169).",
            "A-B plane angle is usually negative because point B lies behind point A; may be positive in Class II (p169).",
            "Increased mandibular plane angle suggests a vertical grower with hyperdivergent facial pattern (p169).",
            "Y axis larger than normal: greater vertical growth of mandible; smaller: greater horizontal growth (p169)."
        ],
        "clinical_pearl": "The A-B plane angle is normally negative (-4.6 degrees) because point B sits behind point A; a positive reading is the Class II warning sign (OAS Reference, p169).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Background",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Describe the Downs analysis with its skeletal and dental parameters, their norms and significance.
* **Short Notes:** (a) Facial angle; (b) Y axis (growth axis); (c) Angle of convexity; (d) A-B plane angle; (e) Inter-incisal angle.
* **Brief Answers:** (1) Downs' sample; (2) Normal facial angle; (3) What does an increased mandibular plane angle suggest? (4) Normal inter-incisal angle (Downs); (5) Upper incisor to A-Pog norm.

### Background *(OAS Reference, p169)*
One of the most frequently used cephalometric analyses is the Downs analysis. Downs had based his findings on **20 Caucasian individuals of 12-17 years** age group belonging to **both the sexes**. Downs analysis consists of **10 parameters** of which **five are skeletal and five are dental**."""
            },
            {
                "title": "2. Skeletal Parameters: Definition, Norm and Significance",
                "content": """Definitions are quoted as printed *(OAS Reference, p169, read from the page image)*.

| Parameter | Definition (verbatim) | Mean (Range) | Significance |
| :--- | :--- | :--- | :--- |
| **Facial angle** | "It is the inside inferior angle formed by the intersection of nasion-pogonion plane and the F.H. plane." (fig 5.a) | 87.8 deg (82 to 95) | Antero-posterior positioning of the mandible in relation to the upper face. **Increases** in skeletal Class III with prominent chin; **decreases** in skeletal Class II. |
| **Angle of convexity** | "This angle is formed by the intersection of a line from nasion to point A and a line from point A to pogonion." (fig 5.b) | 0 deg (-8.5 to 10) | Reveals convexity or concavity of the skeletal profile. Positive or increased: prominent maxillary denture base relative to mandible. Decreased or negative: prognathic profile. |
| **A-B plane angle** | "This angle is formed between a line connecting point A and point B and a line joining nasion to pogonion (facial plane)." (fig 5.c) | -4.6 deg (-9 to 0) | Maxillo-mandibular relationship in relation to the facial plane. Usually negative since point B is behind point A; **positive** may be found in Class II. |
| **Mandibular plane angle** | "The mandibular plane angle is formed by the intersection of the mandibular plane with the F.H. plane." (fig 5.d) | 21.9 deg (17 to 28) | Increased angle suggests a **vertical grower with hyperdivergent facial pattern**. |
| **Y axis (growth axis)** | "This angle is obtained by joining the sella-gnathion line with the F.H. plane." (fig 5.e) | 59 deg in text / 59.4 deg in Table 1 (53 to 66) | Larger in Class II facial patterns than in Class III. Greater than normal: greater **vertical** growth of mandible; smaller: greater **horizontal** growth. |"""
            },
            {
                "title": "3. Dental Parameters: Definition, Norm and Significance",
                "content": """*(OAS Reference, p169, p171, read from the page images)*

| Parameter | Definition (as printed) | Mean (Range) | Significance |
| :--- | :--- | :--- | :--- |
| **Cant of occlusal plane** | Angle between the occlusal plane and the F.H. plane (fig 5.f). Downs constructed the occlusal plane by bisecting the occlusion of the 1st permanent molars and the incisal overbite. | 9.3 deg (1.5 to 14) | Slope of the occlusal plane relative to FH. |
| **Inter-incisal angle** | Angle between the long axes of the upper and lower incisors (fig 5.g). | 135.4 deg (130 to 150.5) | **Decreased** in Class I bimaxillary protrusion and Class II division 1; **increased** in Class II division 2. |
| **Incisor occlusal plane angle** | "The inside inferior angle formed by the intersection between the long axis of lower central incisor and the occlusal plane", read as a plus or minus deviation from a right angle (fig 5.h). | 14.5 deg (3.5 to 20) | Increase suggests increased lower incisor proclination. |
| **Incisor mandibular plane angle** | Angle formed by the long axis of the lower incisor and the mandibular plane (fig 5.i). | 1.4 deg (text -8.5 to 7; Table 1 -8.7 to 7) | Increase indicates lower incisor proclination. |
| **Upper incisor to A-Pog line** | Linear measurement between the incisal edge of the maxillary central incisor and the line joining point A to pogonion (fig 5.j). | 2.7 mm (-1 to 5 mm) | More in upper incisor proclination. |"""
            },
            {
                "title": "4. Table 1: Variables and Norms for Downs Analysis",
                "content": """*(OAS Reference, p172, read from the page image)*

| Variable | Mean value | Range |
| :--- | :--- | :--- |
| **Skeletal** | | |
| Facial angle | 87.8 deg | 82 - 95 deg |
| Angle of convexity | 0 deg | -8.5 - 10 deg |
| A-B plane angle | -4.6 deg | -9 - 0 deg |
| Mandibular plane angle | 21.9 deg | 17 - 28 deg |
| Y axis | 59.4 deg | 53 - 66 deg |
| **Dental** | | |
| Cant of occlusal plane | 9.3 deg | 1.5 - 14 deg |
| Lower incisor to occlusal plane | 14.5 deg | 3.5 - 20 deg |
| Lower incisor to mandibular plane | 1.4 deg | -8.7 - 7 deg |
| Interincisal angle | 135.4 deg | 130 - 150.5 deg |
| Upper incisor to A-Pog | 2.7 mm | -1 - 5 mm |

**Source note (kept as printed):** the text gives the Y axis mean as 59 deg and Table 1 as 59.4 deg; the text gives the incisor mandibular plane range as -8.5 to 7 deg and Table 1 as -8.7 to 7 deg *(p169, p171, p172)*."""
            },
            {
                "title": "5. Must-Draw Diagram: Downs Skeletal and Dental Angles",
                "content": """Draw FH, the facial plane N-Pog (facial angle), N-A and A-Pog (angle of convexity), the A-B line, the mandibular plane, the S-Gn Y axis and the occlusal plane, labelling each norm. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Downs: Skeletal versus Dental Parameters (OAS Reference, p169-172)",
                "headers": ["Group", "Parameters", "Norms"],
                "rows": [
                    ["Skeletal (5)", "Facial angle, angle of convexity, A-B plane angle, mandibular plane angle, Y axis", "87.8, 0, -4.6, 21.9, 59 / 59.4 deg"],
                    ["Dental (5)", "Cant of occlusal plane, inter-incisal, incisor occlusal plane, incisor mandibular plane, upper incisor to A-Pog", "9.3, 135.4, 14.5, 1.4 deg; 2.7 mm"]
                ]
            },
            {
                "title": "Downs Readings in Class II and Class III (OAS Reference, p169)",
                "headers": ["Parameter", "Skeletal Class II", "Skeletal Class III"],
                "rows": [
                    ["Facial angle", "Decreases", "Increases (prominent chin)"],
                    ["A-B plane angle", "May be positive", "-"],
                    ["Y axis", "Larger", "Smaller than in Class II"]
                ]
            }
        ],
        "must_draw": "Downs analysis tracing: FH plane with the facial plane (facial angle 87.8 deg), N-A-Pog (convexity 0 deg), A-B to N-Pog (-4.6 deg), mandibular plane (21.9 deg), S-Gn Y axis (59 deg) and occlusal plane (9.3 deg).",
        "viva_questions": [
            "On what sample did Downs base his analysis? (Answer: 20 Caucasian individuals of 12-17 years, both sexes [p169].)",
            "How many parameters in Downs analysis? (Answer: 10 - five skeletal and five dental [p169].)",
            "Define the facial angle. (Answer: The inside inferior angle formed by the intersection of the nasion-pogonion plane and the FH plane [p169].)",
            "Normal facial angle? (Answer: 87.8 degrees, range 82-95 [p169].)",
            "What happens to the facial angle in skeletal Class III? (Answer: It increases, with a prominent chin [p169].)",
            "How is the angle of convexity formed? (Answer: Line from nasion to point A and line from point A to pogonion [p169].)",
            "What does a negative angle of convexity indicate? (Answer: A prognathic profile [p169].)",
            "Why is the A-B plane angle usually negative? (Answer: Point B is positioned behind point A [p169].)",
            "Normal Downs mandibular plane angle? (Answer: 21.9 degrees, range 17-28 [p169].)",
            "What does an increased mandibular plane angle suggest? (Answer: A vertical grower with hyperdivergent facial pattern [p169].)",
            "How is the Y axis formed? (Answer: Sella-gnathion line with the FH plane [p169].)",
            "Y axis greater than normal means? (Answer: Greater vertical growth of the mandible [p169].)",
            "How did Downs construct the occlusal plane? (Answer: By bisecting the occlusion of the first permanent molars and the incisal overbite [p169].)",
            "Normal inter-incisal angle in Downs? (Answer: 135.4 degrees, range 130-150.5 [p169].)",
            "Where is the inter-incisal angle increased? (Answer: Class II division 2 [p169].)",
            "Normal upper incisor to A-Pog? (Answer: 2.7 mm, range -1 to 5 mm [p171].)"
        ]
    },
    {
        "id": "dx_ch12_steiner_tweed_wits",
        "title": "Steiner Analysis, Tweed Analysis and the Wits Appraisal",
        "badge": "15-Mark Essay Model",
        "category": "Diagnosis",
        "reading_time": "10 min read",
        "key_points": [
            "Steiner analysis was developed by Cecil C. Steiner in 1930 (as printed) to give maximal clinical information with the least number of measurements; it has skeletal, dental and soft tissue parts (OAS Reference, p171-172).",
            "SNA 82 deg, SNB 80 deg, ANB 2 deg, mandibular plane (SN to Go-Gn) 32 deg, occlusal plane to SN 14.5 deg (p172, Table 2 p175).",
            "U1 to NA 22 deg and 4 mm; L1 to NB 25 deg and 4 mm; inter-incisor angle 130 to 131 deg in text, 131 deg in Table 2 (p175).",
            "S line: lips should touch a line from soft tissue chin to the middle of the 'S' formed by the lower border of the nose (p175).",
            "Tweed's diagnostic triangle uses FH, mandibular plane and long axis of lower incisor: FMPA 25 (16-35), IMPA 90 (85-95), FMIA 65 (60-75) deg (p176).",
            "Tweed's objectives: position of the lower incisor and prognosis of a case (p176).",
            "Wits appraisal: perpendiculars from A and B to the functional occlusal plane give AO and BO; used where ANB is unreliable because of nasion position or jaw rotation (p176).",
            "Wits: males BO ahead of AO by 1 mm, females coincide; Class II BO behind AO (positive), Class III BO ahead of AO (negative) (p178)."
        ],
        "clinical_pearl": "ANB depends on where nasion lies and on jaw rotation; when either is in doubt, confirm the sagittal jaw relation with the Wits appraisal on the functional occlusal plane (OAS Reference, p176).",
        "sections": [
            {
                "title": "1. Likely Exam Questions & Background",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Describe the Steiner analysis. Add a note on the Tweed triangle and the Wits appraisal.
* **Short Notes:** (a) SNA, SNB and ANB angles; (b) Tweed's diagnostic triangle; (c) Wits appraisal; (d) Steiner's S line.
* **Brief Answers:** (1) Normal ANB; (2) Normal FMIA; (3) Why is the Wits appraisal used? (4) Which mandibular plane does Steiner use? (5) Wits reading in males and females.

### Background *(OAS Reference, p171-172)*
**Cecil C. Steiner** in the year **1930** (as printed) developed this analysis with the idea of providing **maximal clinical information with the least number of measurements**. The Steiner analysis is divided into three parts: the **skeletal analysis**, the **dental analysis** and the **soft tissue analysis**."""
            },
            {
                "title": "2. Steiner Skeletal Analysis",
                "content": """*(OAS Reference, p172, Fig 6 a-e)*

| Parameter | Definition (as printed) | Mean | Significance |
| :--- | :--- | :--- | :--- |
| **SNA angle** | Angle formed by the intersection of S.N. plane and a line joining nasion and point A. | 82 deg | Relative antero-posterior position of the maxilla to the cranial base. Larger: **prognathic maxilla (Class II)**; smaller: **retrognathic maxilla (Class III)**. |
| **SNB angle** | Angle between the S.N. plane and a line joining nasion to point B. | 80 deg | Antero-posterior position of the mandible to the cranial base. Increase: **prognathic mandible (Class III)**; less: **retrusive mandible (Class II)**. |
| **ANB angle** | Formed by the intersection of lines joining nasion to point A and nasion to point B. | 2 deg | Relative position of maxilla and mandible to each other. Increase: **Class II** skeletal tendency; less than normal or negative: **skeletal Class III**. |
| **Mandibular plane angle** | Angle between S.N. plane and the mandibular plane; the mandibular plane here connects **gonion and gnathion**. | 32 deg | Growth pattern: lower angle = **horizontal** growing face; increased = **vertical** growing individual. |
| **Occlusal plane angle** | Angle between the occlusal plane and the S.N. plane; the occlusal plane passes through the overlapping cusps of first premolars and first molars. | 14.5 deg | Relation of the occlusal plane to cranium and face; also indicates growth pattern. |"""
            },
            {
                "title": "3. Steiner Dental and Soft Tissue Analysis (Table 2)",
                "content": """### Dental Analysis *(OAS Reference, p172, p175, Fig 6 f-j)*
| Parameter | Definition (as printed) | Mean | Significance |
| :--- | :--- | :--- | :--- |
| **Upper incisor to N-A (angle)** | Angle formed by the long axis of the upper central incisors and the line joining nasion to point A. | 22 deg | Relative inclination of upper incisors; increased in proclined upper incisors as in **Class II division 1**. |
| **Upper incisor to N-A (linear)** | Linear measurement between the labial surface of the upper central incisor and the N-A line. | 4 mm | Upper incisor position; increases with proclined upper incisors. |
| **Lower incisor to N-B (angle)** | Angle between the N-B plane and the long axis of the lower incisor. | 25 deg | Increased: proclination; decreased: upright or retroclined lower incisors. |
| **Lower incisor to N-B (linear)** | Linear distance between the labial surface of the lower central incisor and the N-B line. | 4 mm | Increase indicates proclined lower incisors. |
| **Inter-incisor angle** | Angle between the long axes of the upper and lower central incisors. | 130 to 131 deg (text); 131 deg (Table 2) | Reduced in **Class II division 1** or **Class I bimax**; larger in **Class II division 2**. |

### Soft Tissue Analysis: S Line *(p175-176, Fig 6 k)*
According to Steiner the lips in a well balanced face should **touch** a line extending from the **soft tissue contour of the chin to the middle of an 'S' formed by the lower border of the nose**.
* Lips beyond the line: **protrusive**, interpreted as a **convex** profile.
* Lips behind the line: **retrusive**; the patient may have a **concave** profile.

### Table 2: Variables and Norms for Steiner Analysis *(p175, read from the page image)*
| Variable | Mean value |
| :--- | :--- |
| **Skeletal** | |
| SNA angle | 82 deg |
| SNB angle | 80 deg |
| ANB angle | 02 deg |
| Occlusal plane angle | 14.5 deg |
| Mandibular plane angle | 32 deg |
| **Dental** | |
| Upper incisor to NA (angle) | 22 deg |
| Upper incisor to NA (linear) | 4 mm |
| Lower incisor to NB (angle) | 25 deg |
| Lower incisor to NB (linear) | 4 mm |
| Interincisal angle | 131 deg |"""
            },
            {
                "title": "4. Tweed Analysis: The Diagnostic Triangle",
                "content": """The Tweed analysis makes use of **three planes** that form a **diagnostic triangle** *(OAS Reference, p175-176, Fig 7)*:
* a. Frankfort horizontal plane
* b. Mandibular plane
* c. Long axis of lower incisor

**Objectives:** determination of the **position of the lower incisor** and evaluation of **prognosis** of a case *(p176)*.

| Angle | Definition (as printed) | Mean | Range (table) |
| :--- | :--- | :--- | :--- |
| **Frankfort mandibular plane angle (FMPA)** | Angle formed by the intersection of the Frankfort horizontal plane with the mandibular plane. | 25 deg | 16 - 35 deg |
| **Incisor mandibular plane angle (IMPA)** | Angle formed by the intersection of the long axis of the lower incisor with the mandibular plane; indicates the inclination of the lower incisor. | 90 deg | 85 - 95 deg |
| **Frankfort mandibular incisor angle (FMIA)** | Angle formed by the intersection of the long axis of the lower incisor with the F.H. plane. | 65 deg | 60 - 75 deg |

*Source note:* the Tweed norms table on p176 is printed with the label "Table 2", the same number as the Steiner table on p175; kept as printed."""
            },
            {
                "title": "5. The Wits Appraisal",
                "content": """> **Wits appraisal:** "The wits appraisal is a measure of the extent to which the maxilla and the mandible are related to each other in the antero-posterior or sagittal plane." *(OAS Reference, p176)*

**Indication:** used in cases where the **ANB angle** is considered not so reliable due to factors such as **position of nasion** and **rotation of the jaws** *(p176)*.

**Method** *(p176, Fig 8)*
1. A **functional occlusal plane** is drawn through the overlapping cusps of first premolars and first molars.
2. Perpendiculars are drawn to the occlusal plane from **points A and B**.
3. The points of contact of these perpendiculars on the occlusal plane are termed **AO and BO**.
4. The distance between AO and BO gives the antero-posterior relation between the two jaws.

**Norms and reading** *(p178)*
| Situation | Reading |
| :--- | :--- |
| Males | Point BO is **ahead of AO by 1 mm** |
| Females | Points AO and BO **coincide** |
| Skeletal Class II tendency | BO usually **behind** AO (read as a **positive** reading) |
| Skeletal Class III pattern | BO located **ahead** of AO (read as a **negative** reading) |"""
            },
            {
                "title": "6. Must-Draw Diagrams: Tweed Triangle and Wits Appraisal",
                "content": """Draw the Tweed triangle formed by FH, the mandibular plane and the long axis of the lower incisor with FMPA 25, IMPA 90 and FMIA 65 degrees; beside it, the functional occlusal plane with perpendiculars from A and B meeting it at AO and BO. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "SNA, SNB and ANB Interpretation (OAS Reference, p172)",
                "headers": ["Angle (norm)", "Increased", "Decreased"],
                "rows": [
                    ["SNA (82 deg)", "Prognathic maxilla (Class II)", "Retrognathic maxilla (Class III)"],
                    ["SNB (80 deg)", "Prognathic mandible (Class III)", "Retrusive mandible (Class II)"],
                    ["ANB (2 deg)", "Class II skeletal tendency", "Less than normal or negative: skeletal Class III"]
                ]
            },
            {
                "title": "ANB versus Wits Appraisal (OAS Reference, p172, p176-178)",
                "headers": ["Feature", "ANB angle", "Wits appraisal"],
                "rows": [
                    ["Reference", "Nasion (lines N-A and N-B)", "Functional occlusal plane"],
                    ["Norm", "2 deg", "Males BO 1 mm ahead of AO; females coincide"],
                    ["Class II", "Increased", "BO behind AO (positive)"],
                    ["Class III", "Less than normal or negative", "BO ahead of AO (negative)"],
                    ["Limitation / use", "Affected by position of nasion and rotation of the jaws", "Used where ANB is not reliable"]
                ]
            },
            {
                "title": "Inter-incisal Angle: Downs versus Steiner (OAS Reference, p169, p175)",
                "headers": ["Analysis", "Norm", "Decreased in", "Increased in"],
                "rows": [
                    ["Downs", "135.4 deg (130-150.5)", "Class I bimaxillary protrusion, Class II div 1", "Class II div 2"],
                    ["Steiner", "130 to 131 deg (text), 131 deg (table)", "Class II div 1, Class I bimax", "Class II div 2"]
                ]
            }
        ],
        "must_draw": "Steiner SNA / SNB / ANB angles at nasion, the Tweed diagnostic triangle (FMPA 25, IMPA 90, FMIA 65 deg) and the Wits appraisal with AO and BO on the functional occlusal plane.",
        "viva_questions": [
            "Who developed the Steiner analysis and with what idea? (Answer: Cecil C. Steiner, 1930 as printed; maximal clinical information with the least number of measurements [p171].)",
            "Three parts of the Steiner analysis? (Answer: Skeletal, dental and soft tissue [p172].)",
            "Normal SNA, SNB and ANB? (Answer: 82, 80 and 2 degrees [p172].)",
            "SNA larger than normal indicates? (Answer: Prognathic maxilla (Class II) [p172].)",
            "Negative ANB suggests? (Answer: Skeletal Class III [p172].)",
            "Steiner's mandibular plane and its norm to SN? (Answer: Gonion-gnathion; 32 degrees [p172].)",
            "Steiner occlusal plane angle norm? (Answer: 14.5 degrees to SN [p172].)",
            "Upper incisor to NA norms? (Answer: 22 degrees and 4 mm [p175].)",
            "Lower incisor to NB norms? (Answer: 25 degrees and 4 mm [p175].)",
            "What is Steiner's S line? (Answer: Line from soft tissue chin to the middle of the 'S' formed by the lower border of the nose; lips should touch it [p175].)",
            "Lips ahead of the S line mean? (Answer: Protrusive lips, convex profile [p175].)",
            "Planes of the Tweed triangle? (Answer: FH, mandibular plane and long axis of lower incisor [p176].)",
            "Tweed norms? (Answer: FMPA 25 (16-35), IMPA 90 (85-95), FMIA 65 (60-75) degrees [p176].)",
            "Objectives of Tweed analysis? (Answer: Determine the position of the lower incisor and evaluate prognosis [p176].)",
            "When is the Wits appraisal used? (Answer: When ANB is not reliable due to the position of nasion and rotation of the jaws [p176].)",
            "Normal Wits reading in males and females? (Answer: Males BO ahead of AO by 1 mm; females AO and BO coincide [p178].)",
            "Wits in skeletal Class II? (Answer: BO behind AO, a positive reading [p178].)"
        ]
    }
]
