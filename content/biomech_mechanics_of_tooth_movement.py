# -*- coding: utf-8 -*-
"""
Orthodontics Pro - Section 5: Biomechanics
Chapter 16: The Mechanics of Tooth Movement (OAS Reference, PDF pages 213-220)

Essay topics:
1. Basic Mechanics: Force, Stress and Strain, Couple, Centre of Resistance, Moment and Centre of Rotation
2. Types of Tooth Movement and Types of Orthodontic Force

Textbook headings (coverage list):
Introduction: Newton's first law, mechanics defined, 3 areas of application, 3 levels of response -> Topic 1, sections 1 and 3
Force -> Topic 1, section 1 and 3
Stress and strain -> Topic 1, sections 1 and 3
Couple (Fig 1) -> Topic 1, section 4
Centre of resistance (Fig 2, Fig 3) -> Topic 1, section 4
Moment (Fig 4) -> Topic 1, section 4
Centre of rotation (Fig 5) -> Topic 1, section 5
Types of tooth movement: tipping (controlled, uncontrolled), bodily, intrusion, extrusion, rotation, torquing, uprighting (Fig 6) -> Topic 2, sections 2-3
Scientific classification: pure translation, pure rotation (transverse, long-axis), generalized rotation -> Topic 2, section 4
Types of force: continuous, intermittent, interrupted (Fig 7), Nikolai's terminology note -> Topic 2, section 5
References -> not clinical content
"""

CHAPTERS = [
    {
        "id": "biomech_ch16_force_couple_resistance_moment",
        "title": "Basic Mechanics: Force, Stress and Strain, Couple, Centre of Resistance, Moment and Centre of Rotation",
        "badge": "15-Mark Essay Model",
        "category": "Biomechanics",
        "reading_time": "8 min read",
        "key_points": [
            "Mechanics: the branch of engineering science that describes the effect of force on a body (OAS Reference, p213).",
            "Force is a vector with magnitude, direction and point of application; in the metric system expressed in grams (p213-214).",
            "Stress is force per unit area; strain is internal distortion per unit area (p214).",
            "Couple: two equal, opposite, parallel but non-collinear forces; produces pure rotation (p214).",
            "Centre of resistance: single-rooted tooth, between one third and one half of the root apical to the alveolar crest; multi-rooted, between the roots 1-2 mm apical to the furcation (p214).",
            "Root length, alveolar bone height, root morphology and number of roots change the centre of resistance (p214-215).",
            "Moment = force x perpendicular distance from the centre of resistance; unit gram millimetres (p215).",
            "Centre of rotation is variable: apex in controlled tipping, infinity in perfect translation (p215-216)."
        ],
        "clinical_pearl": "Forces are applied at the crown, never through the centre of resistance, so every push also produces a moment; manipulating force magnitude or its distance from the centre of resistance is how the clinician chooses the type of tooth movement (OAS Reference, p215).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Define and explain the following: force, couple, centre of resistance, moment and centre of rotation. Add a note on their clinical significance.
* **Short Notes:** (a) Centre of resistance; (b) Couple; (c) Moment of a force; (d) Centre of rotation.
* **Brief Answers:** (1) Unit of moment; (2) Centre of resistance of a molar; (3) Define stress and strain; (4) What does a couple produce? (5) Centre of rotation in translation.

### Definitions *(OAS Reference)*
> **Newton's first law (quoted at the start of the chapter):** "Every body continues in its state of rest or of uniform motion in a straight line, unless it is compelled to change that state by forces impressed upon it (Sir Isaac Newton) - and teeth are no exception." *(OAS Reference, p213)*

> **Mechanics:** "Mechanics is defined as that branch of engineering science that describes the effect of force on a body." *(OAS Reference, p213)*

> **Force:** "Force can be defined as an act upon a body that changes or tends to change the state of rest or of uniform motion of that body." *(OAS Reference, p213)*

> **Stress and strain:** "Stress is the force applied per unit area while strain can be defined as the internal distortion per unit area." *(OAS Reference, p214)*

> **Couple:** "Couple is a pair of concentrated forces having equal magnitude and opposite direction with parallel but non-collinear line of action." *(OAS Reference, p214)*

> **Centre of resistance:** "Centre of resistance of a tooth can be defined as that point on the tooth when a single force is passed through it, would bring about its translation along the line of action of the force." *(OAS Reference, p214)*

> **Moment:** "Moment can be defined as the measure of rotational potential of a force with respect to a specific axis." *(OAS Reference, p215)*

> **Centre of rotation:** "Centre of rotation is a point, about which a body appears to have rotated, as determined from its initial and final positions." *(OAS Reference, p215)*"""
            },
            {
                "title": "2. Classification: Disciplines, Applications and Levels of Response",
                "content": """*(OAS Reference, p213)*
### Three Disciplines Applied to Tooth Movement
Physics, Mathematics and Engineering.

### Understanding Mechanics Applies in 3 Areas
1. Precise application of forces.
2. A better understanding of clinical and histological response to various magnitudes of force.
3. Improving the design of orthodontic appliances.

### Response of a Tooth to Force: 3 Levels
* Clinical
* Cellular
* **Stress-strain** level of activity within the investing tissues - the **least understood**. No stress-strain gauges exist at present that can be placed within the periodontium; almost all assumptions about periodontal stress-strain are based on mathematical formulations and conclusions."""
            },
            {
                "title": "3. Principles: Force, Stress and Strain",
                "content": """### Force *(OAS Reference, p213-214)*

| Property | Detail |
| :--- | :--- |
| Nature | A **vector**: definite **magnitude**, specific **direction** and a **point of application** |
| Clinical form | Either a **'push'** or a **'pull'** |
| Unit (metric) | **Grams** |
| Source | Generated by a variety of orthodontic appliances; orthodontic correction is based on application of appropriate force on the teeth |

### Stress and Strain *(p214)*

* Inter-related: **stress** is an **external force** acting upon a body, while **strain** is the **resultant of stress** on that body.
* Strain can be expressed as a change in either the **external dimension** or **internal energy** of the body."""
            },
            {
                "title": "4. Couple, Centre of Resistance and Moment",
                "content": """### Couple *(OAS Reference, p214, Fig 1)*

* Two forces of the same magnitude, parallel, acting in opposite directions, with **non-collinear** lines of action.
* A couple acting upon a body brings about **pure rotation**.
* **Fig 1 (read from the page image):** (A) a bar with **50 grams** acting downward and **50 grams** acting upward, each **10 mm** from the centre; (B) clinical application of a couple in the **treatment of rotations** (opposite forces on the labial and lingual of a rotated tooth).

### Centre of Resistance *(p214-215, Figs 2 and 3)*

* Every free body behaves as if its mass is concentrated at one point on which it can be balanced: the **centre of gravity**.
* Teeth cannot move freely; they are restricted by the investing tissues round their roots. The analogous point is the **centre of resistance**.
* Generally **constant** for a tooth.

| Tooth | Location |
| :--- | :--- |
| **Single-rooted** | Between **one third and one half of the root**, apical to the alveolar crest |
| **Multi-rooted** | **Between the roots, 1 - 2 mm apical to the furcation** |

* Exists for a single tooth, units of teeth, the entire dental arch and the jaws; knowing it is very important in planning appropriate mechanotherapy.

**Factors changing the centre of resistance** *(p214-215)*:

| Factor | Effect |
| :--- | :--- |
| **Root length** | Longer the root, the more **apically** it lies |
| **Alveolar bone height** | Higher alveolar crest places it more **coronally** |
| Root morphology and number of roots | Also influence its location |

**Fig 3 caption** *(p215, printed)*: (A) normal alveolar bone; (B) **alveolar bone loss results in apical shift** of the centre of resistance; (C) **root resorption and shortening** results in a **more coronal** centre of resistance.
*Note:* Fig 3 captions are given exactly as printed.

### Moment *(p215, Fig 4)*

* Orthodontic forces are most commonly applied at the **crowns**, seldom through the centre of resistance, so they produce **linear motion and rotation**. The moment is the **tendency for a force to produce rotation**.
* **Moment = Magnitude of force x distance** (perpendicular distance from the centre of resistance to the line of action of the force).
* Unit: **gram millimetres**.
* Two variables: **magnitude of force** and **distance from the centre of resistance**; either can be manipulated to produce the desired force system.
* **Fig 4 (read from the page image):** **100 grams** at **10 mm** from the centre of resistance gives a **moment of 1000 gm mm**."""
            },
            {
                "title": "5. Centre of Rotation",
                "content": """*(OAS Reference, p215-216, Fig 5)*

* A **variable** point, changing with the type of tooth movement; can be anywhere **on or off** the tooth.
* Controlled crown tipping: at the **root apex**. Perfect translation: at **infinity**.
* Clinically a tooth follows an irregular path to its final position, so the centre of rotation **changes several times**.

| Fig 5 | Movement | Centre of rotation |
| :--- | :--- | :--- |
| A | Torquing | At the **incisal edge** |
| B | Controlled tipping | At the **root apex** |
| C | Uncontrolled tipping | **Away from the root apex** |
| D | Intrusion or extrusion | **Outside the tooth** |"""
            },
            {
                "title": "6. Must-Draw Diagram: Couple, Centre of Resistance and Moment",
                "content": """Draw (1) a couple of two 50 g forces 10 mm either side of a centre acting in opposite directions; (2) a single-rooted tooth with the centre of resistance one third to one half down the root and a molar with it 1-2 mm apical to the furcation; (3) an incisor with a 100 g force 10 mm from the centre of resistance giving 1000 gm mm. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Centre of Resistance versus Centre of Rotation (OAS Reference, p214-216)",
                "headers": ["Feature", "Centre of resistance", "Centre of rotation"],
                "rows": [
                    ["Definition", "Point through which a single force gives translation", "Point about which the body appears to have rotated"],
                    ["Constancy", "Generally constant", "Variable with type of movement"],
                    ["Altered by", "Root length, alveolar bone height, root form and number", "Force system applied"],
                    ["Example", "Single root: 1/3-1/2 of root apical to crest; multi-root: 1-2 mm apical to furcation", "Controlled tipping: apex; translation: infinity"]
                ]
            },
            {
                "title": "Stress versus Strain (OAS Reference, p214)",
                "headers": ["Feature", "Stress", "Strain"],
                "rows": [
                    ["Definition", "Force applied per unit area", "Internal distortion per unit area"],
                    ["Nature", "External force acting on a body", "Resultant of stress on that body"],
                    ["Expressed as", "-", "Change in external dimension or internal energy"]
                ]
            }
        ],
        "must_draw": "Couple (two 50 g forces, 10 mm either side, opposite directions); centre of resistance of single-rooted and multi-rooted teeth; moment of 100 g x 10 mm = 1000 gm mm; centres of rotation for torquing, controlled and uncontrolled tipping and intrusion.",
        "viva_questions": [
            "Define mechanics. (Answer: The branch of engineering science that describes the effect of force on a body [p213].)",
            "Three disciplines applied to tooth movement? (Answer: Physics, mathematics, engineering [p213].)",
            "Three levels of tooth response to force? (Answer: Clinical, cellular, stress-strain; the last least understood [p213].)",
            "Define force. (Answer: An act upon a body that changes or tends to change its state of rest or uniform motion [p213].)",
            "Three properties of force as a vector? (Answer: Magnitude, direction, point of application [p213].)",
            "Unit of force in the metric system as used here? (Answer: Grams [p214].)",
            "Define stress and strain. (Answer: Stress, force per unit area; strain, internal distortion per unit area [p214].)",
            "Define a couple. (Answer: Two equal, opposite, parallel but non-collinear forces [p214].)",
            "What movement does a couple produce? (Answer: Pure rotation [p214].)",
            "Define centre of resistance. (Answer: The point through which a single force brings about translation along its line of action [p214].)",
            "Centre of resistance of a single-rooted tooth? (Answer: Between one third and one half of the root apical to the alveolar crest [p214].)",
            "Of a multi-rooted tooth? (Answer: Between the roots, 1-2 mm apical to the furcation [p214].)",
            "Factors altering the centre of resistance? (Answer: Root length, alveolar bone height, root morphology and number [p214-215].)",
            "Formula and unit of moment? (Answer: Force x perpendicular distance from centre of resistance; gram millimetres [p215].)",
            "Moment of 100 g applied 10 mm from the centre of resistance? (Answer: 1000 gm mm [p215].)",
            "Centre of rotation in perfect translation? (Answer: At infinity [p216].)",
            "Centre of rotation in torquing? (Answer: At the incisal edge [p216].)"
        ]
    },
    {
        "id": "biomech_ch16_types_tooth_movement_force",
        "title": "Types of Tooth Movement and Types of Orthodontic Force",
        "badge": "15-Mark Essay Model",
        "category": "Biomechanics",
        "reading_time": "7 min read",
        "key_points": [
            "Tooth movements: tipping, bodily movement, intrusion, extrusion, torquing, uprighting; rotation is also described (OAS Reference, p216-217).",
            "Controlled tipping: centre of rotation at the apex; uncontrolled tipping: centre of rotation apical to and very close to the centre of resistance (p217).",
            "Translation (bodily movement): line of force passes through the centre of resistance; all points move equally (p217).",
            "Scientific classification: pure translation, pure rotation (transverse, long-axis), generalized rotation (p217-219).",
            "Forces by duration: continuous (light wire appliance), intermittent (removable active plates), interrupted (night-wear extra-oral appliance) (p219-220).",
            "Interrupted force example: 200-300 gms for 10-14 hours a day (p220).",
            "Terminology of interrupted and intermittent forces follows Robert J. Nikolai (p220)."
        ],
        "clinical_pearl": "If malocclusion is the disease in orthodontics, force is its medicine - yet a continuous or larger force does not simply mean continuous or faster movement; the rate depends on the biologic response (OAS Reference, p219-220).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Classify and describe the types of orthodontic tooth movement. Add a note on the types of orthodontic force.
* **Short Notes:** (a) Controlled versus uncontrolled tipping; (b) Continuous, intermittent and interrupted forces; (c) Pure rotation; (d) Torquing.
* **Brief Answers:** (1) Define intrusion; (2) Define uprighting; (3) Example of an intermittent force appliance; (4) Two types of pure rotation; (5) What is generalized rotation?

### Definitions *(OAS Reference)*
> **Tipping:** "Tipping is a simple type of tooth movement where a single force is applied to the crown which results in movement of the crown in the direction of the force and the root in the opposite direction." *(OAS Reference, p216; OCR "the-ract" read as "the root")*

> **Controlled tipping:** "Controlled tipping of a tooth occurs when a tooth tips about a centre of rotation at its apex." *(OAS Reference, p217)*

> **Uncontrolled tipping:** "Uncontrolled tipping of a tooth describes the movement of a tooth that occurs about a centre of rotation apical to and very close to the centre of resistance." *(OAS Reference, p217)*

> **Bodily movement (translation):** "If the line of action of an applied force passes through the centre of resistance of a tooth, all the points on the tooth will move an equal distance in the same direction signifying a bodily displacement. This is called translation." *(OAS Reference, p217)*

> **Intrusion:** "Intrusion is the bodily displacement of a tooth along its long axis in an apical direction." *(OAS Reference, p217)*

> **Extrusion:** "Extrusion is the bodily displacement of a tooth along its long axis in an occlusal direction." *(OAS Reference, p217)*

> **Rotation:** "Rotations are labial or lingual movements of a tooth around its long axis." *(OAS Reference, p217)*

> **Torquing:** "Torquing can be considered as a reverse tipping characterized by lingual movement of the root." *(OAS Reference, p217)*

> **Uprighting:** "Tipping these roots back to get a parallel orientation is termed uprighting." *(OAS Reference, p217)*

> **Continuous force:** "It is an active orthodontic force that decreases little in magnitude between appointment periods." *(OAS Reference, p219)*

> **Intermittent force:** "It is an active orthodontic force that decays to zero magnitude or nearly so prior to the next appointment." *(OAS Reference, p219)*

> **Interrupted force:** "It is an orthodontic or orthopeadic force that is inactive for intervals of time between appointments." *(OAS Reference, p220)*"""
            },
            {
                "title": "2. Classification: Types of Tooth Movement",
                "content": """Teeth move in all 3 planes of space - sagittal, coronal and transverse *(OAS Reference, p216)*.

### Commonly Encountered Movements *(p216)*

1. Tipping
2. Bodily movement
3. Intrusion
4. Extrusion
5. Torquing
6. Uprighting

(Rotation is also described in the text, p217.)

### Scientific Classification *(p217)*

1. Pure translation
2. Pure rotation
3. Generalized rotation"""
            },
            {
                "title": "3. Description of Each Tooth Movement",
                "content": """*(OAS Reference, p216-217, Fig 6)*

| Movement | What Happens | Key Point |
| :--- | :--- | :--- |
| **Tipping** | Single force on the crown; crown moves with the force, root opposite | **Simplest** tooth movement; two types |
| **Controlled tipping** | Tips about a centre of rotation **at the apex**; lingual crown movement with **minimal labial root movement** | Centre of rotation at apex |
| **Uncontrolled tipping** | Centre of rotation **apical to and very close to the centre of resistance**; crown one way, root the other | Root moves opposite |
| **Bodily movement** | Line of force through the centre of resistance; all points move equally in the same direction | Translation |
| **Intrusion** | Bodily displacement along the long axis **apically** | - |
| **Extrusion** | Bodily displacement along the long axis **occlusally** | - |
| **Rotation** | Labial or lingual movement **around the long axis** | - |
| **Torquing** | **Reverse tipping**; lingual movement of the root | - |
| **Uprighting** | Crowns tipped mesio-distally with roots the opposite way during treatment; roots tipped back to a **parallel** orientation | - |

**Fig 6 caption as printed** *(p218)*: (A) Uncontrolled tipping, (B) Controlled tipping, (C) Translation, (D) Torquing, (E) Uprighting, (F) Rotation, (G) Intrusion, (H) Extrusion."""
            },
            {
                "title": "4. Pure Translation, Pure Rotation and Generalized Rotation",
                "content": """*(OAS Reference, p217-219)*
### Pure Translation
All points on the tooth move an **equal distance in the same direction**; the line of action passes through the **centre of resistance**. Three types:

1. Intrusion
2. Extrusion
3. Bodily movement (mesio-distal, labio-lingual)

### Pure Rotation
> "A displacement of the body, produced by a couple, characterized by the centre of rotation coinciding with the centre of resistance i.e. the movement of points of the tooth along the area of a circle, with the centre of resistance being the centre of the circle." *(OAS Reference, p217)*

| Type | Description | Example |
| :--- | :--- | :--- |
| **Transverse rotation** | Long-axis orientation **changes** | Tipping and torquing |
| **Long-axis rotation** | Angulation of the long axis **not altered** | Rotation of a tooth around its long axis |

### Generalized Rotation
Any movement that is not pure translation or rotation is a **combination of both** and is termed generalized rotation; seen in routine clinical practice *(p217, p219)*."""
            },
            {
                "title": "5. Types of Force by Duration",
                "content": """*(OAS Reference, p219-220, Fig 7)*

| Type | Definition | Example | Appliance Requirement | Tissue Response |
| :--- | :--- | :--- | :--- | :--- |
| **Continuous** | Decreases little in magnitude between appointments | **Light wire appliance** | Highly **flexible** components; activation to a relatively **low** force level | Direct resorption of the socket; should not occlude more than a small percentage of PDL vessels; no 'rest period', so little interference with soft tissue can be tolerated |
| **Intermittent** | Decays to zero or nearly so before the next appointment | **Removable active plates** | **High stiffness**; initial activation **twice** the expected corresponding soft-tissue deformation | Greater force gives **undermining resorption**; force then decays so necrosed soft tissue repairs and blood supply resumes |
| **Interrupted** | Orthodontic or orthopaedic force inactive for intervals between appointments; cyclic, long-term magnitude-time pattern | **Extra-oral appliance worn only at night** | See prerequisites below | - |

### Prerequisites for an Interrupted Force *(p220)*

* a. It should deliver **heavy** forces.
* b. There should be **no force decay**.
* c. A specific magnitude-time pattern, for example **200 - 300 gms** of force **10 - 14 hours a day**.
* d. The inactive period each day must be sufficient to keep the PDL healthy over the total period of use.

### Fig 7 Graph *(p219, read from the page image)*
Force against duration: **interrupted** force is a high flat line broken into segments; **continuous** force declines slowly and stays fairly level; **intermittent** force starts high and falls steeply to zero.

### Notes *(p220)*

* A continuous force does not necessarily bring continuous movement, nor does increased force mean increased movement; the rate depends on complex biologic responses not yet clearly understood.
* The terms interrupted and intermittent are interpreted differently by different authors; this description follows **Robert J. Nikolai**."""
            },
            {
                "title": "6. Must-Draw Diagram: Types of Tooth Movement and Force-Time Graph",
                "content": """Draw outlines of an incisor before and after for uncontrolled tipping, controlled tipping, translation, torquing, intrusion and extrusion, marking the centre of rotation; beside it, the force-duration graph for continuous, intermittent and interrupted forces. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Controlled versus Uncontrolled Tipping (OAS Reference, p217)",
                "headers": ["Feature", "Controlled tipping", "Uncontrolled tipping"],
                "rows": [
                    ["Centre of rotation", "At the apex", "Apical to and very close to the centre of resistance"],
                    ["Root", "Minimal labial movement", "Moves opposite to the crown"]
                ]
            },
            {
                "title": "Continuous versus Intermittent versus Interrupted Force (OAS Reference, p219-220)",
                "headers": ["Feature", "Continuous", "Intermittent", "Interrupted"],
                "rows": [
                    ["Between visits", "Decreases little", "Decays to zero or nearly", "Inactive for intervals"],
                    ["Example", "Light wire appliance", "Removable active plates", "Night-time extra-oral appliance"],
                    ["Appliance", "Highly flexible, low activation", "High stiffness, activation twice soft-tissue deformation", "Heavy force, no decay, 200-300 g for 10-14 h a day"],
                    ["Resorption", "Direct", "Undermining", "-"]
                ]
            },
            {
                "title": "Transverse versus Long-Axis Rotation (OAS Reference, p217)",
                "headers": ["Feature", "Transverse rotation", "Long-axis rotation"],
                "rows": [
                    ["Long axis", "Orientation changes", "Angulation not altered"],
                    ["Example", "Tipping, torquing", "Rotation around the long axis"]
                ]
            }
        ],
        "must_draw": "Before and after outlines of an incisor for uncontrolled and controlled tipping, translation, torquing, intrusion and extrusion with centres of rotation; and the force against duration graph of continuous, intermittent and interrupted forces.",
        "viva_questions": [
            "List the commonly encountered tooth movements. (Answer: Tipping, bodily movement, intrusion, extrusion, torquing, uprighting [p216].)",
            "Simplest tooth movement? (Answer: Tipping [p216].)",
            "Centre of rotation in controlled tipping? (Answer: At the apex [p217].)",
            "Centre of rotation in uncontrolled tipping? (Answer: Apical to and very close to the centre of resistance [p217].)",
            "Define translation. (Answer: Force through the centre of resistance moves all points an equal distance in the same direction [p217].)",
            "Define intrusion. (Answer: Bodily displacement along the long axis in an apical direction [p217].)",
            "Define torquing. (Answer: Reverse tipping with lingual movement of the root [p217].)",
            "Define uprighting. (Answer: Tipping roots back to a parallel orientation [p217].)",
            "Scientific classification of tooth movement? (Answer: Pure translation, pure rotation, generalized rotation [p217].)",
            "Three types of pure translation? (Answer: Intrusion, extrusion, bodily movement [p217].)",
            "Two types of pure rotation? (Answer: Transverse and long-axis [p217].)",
            "What is generalized rotation? (Answer: A combination of translation and rotation [p219].)",
            "Three types of force by duration? (Answer: Continuous, intermittent, interrupted [p219].)",
            "Example of continuous force? (Answer: Light wire appliance [p219].)",
            "Example of intermittent force? (Answer: Removable active plates [p219].)",
            "Example of interrupted force? (Answer: Extra-oral appliance worn only at night [p220].)",
            "Typical interrupted force pattern? (Answer: 200-300 gms for 10-14 hours a day [p220].)",
            "Whose terminology for interrupted and intermittent force does OAS follow? (Answer: Robert J. Nikolai [p220].)"
        ]
    }
]
