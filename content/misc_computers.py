# -*- coding: utf-8 -*-
"""
Orthodontics Pro - Section 11: Miscellaneous
Chapter 41: Computers in Orthodontics (OAS Reference, PDF pages 509-520)

Essay topics:
1. Computers in Orthodontics: Components and Applications
2. Computerized Cephalometrics, Computer-Aided Diagnosis and Imaging

Textbook headings (coverage list):
Introduction: computer, data and information -> Topic 1, section 1
Characteristics: speed, accuracy and reliability, memory, integrity, versatility -> Topic 1, section 2
Components of a computer system; Fig 1 -> Topic 1, section 3
Uses of computers: administrative, clinical, other -> Topic 1, section 4
Computerized scheduling; dental patient record; Fig 2 -> Topic 1, section 5
Practice management; patient education; case presentations; dental imaging; Fig 3, 5 -> Topic 1, section 6
Continuing medical education and research; communications and entertainment; Fig 4, 6 -> Topic 1, section 7
Computerized cephalometric systems: RMO's JOE, PorDios, Digi Graph -> Topic 2, sections 2-4
Computer-aided diagnosis -> Topic 2, section 5
Medical imaging: ultrasound, CAT, NMR -> Topic 2, section 6
Conclusion -> Topic 1, section 7
References -> not clinical content
"""

CHAPTERS = [
    {
        "id": "misc_ch41_computers_applications",
        "title": "Computers in Orthodontics: Components and Applications",
        "badge": "Short Note Model",
        "category": "Miscellaneous",
        "reading_time": "11 min read",
        "key_points": [
            "Computer: an automatic electronic device that accepts data, operates on it as instructed and supplies the results (OAS Reference, p509).",
            "Data are raw facts; information is data placed into a meaningful context (p509).",
            "Characteristics: speed, accuracy and reliability, memory, integrity, versatility (p510).",
            "Hardware is what can be seen and touched; software is the set of instructions (p510).",
            "CPU: arithmetic logic unit, registers, control section, internal bus (p510).",
            "Internal memory: RAM and ROM; external: floppy, CD-ROM, hard disk, magnetic tape (p512).",
            "Uses: administrative, clinical and other applications (p512).",
            "E.D.P.R.: electronic dental patient record (p513).",
            "Digital cameras record on memory cards, without conventional film (p516)."
        ],
        "clinical_pearl": "For a short note divide the answer into three: administrative (runs the clinic), clinical (treats the patient) and other (teaches the dentist), with four or five examples of each (OAS Reference, p512-513).",
        "sections": [
            {
                "title": "1. Likely Exam Questions, Definitions & Terminology",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Discuss the applications of computers in orthodontics.
* **Short Notes:** (a) Characteristics of a computer; (b) Components of a computer system; (c) Electronic dental patient record; (d) Dental imaging; (e) Clinical applications of computers.
* **Brief Answers:** (1) Data versus information; (2) Hardware versus software; (3) Parts of the CPU; (4) Expand E.D.P.R.; (5) Name three administrative uses.

### Definitions *(OAS Reference)*
> **Computer:** "A computer can be described as an automatic electronic device capable of accepting information (data), perform operations and calculations according to the instructions given and supply the results of the operations." *(OAS Reference, p509)*

> **Data and information:** "Data are raw facts while information can be said to be data that is placed into a meaningful context for use by humans." *(OAS Reference, p509)*

> **Software:** "The software is an organized set of ready-made or specially written instructions that makes the equipment work." *(OAS Reference, p510)*

**Why computers help** *(p509)*: they do mundane, repetitive tasks consistently, where human performance declines over time; communicate with greater speed and accuracy; compute rapidly; and store, retrieve and rearrange large amounts of disconnected data. Humans handle **information** better; computers handle **data** better."""
            },
            {
                "title": "2. Characteristics of a Computer",
                "content": """*(OAS Reference, p510)*

| Characteristic | Meaning |
| :--- | :--- |
| **Speed** | Medium sized computers execute over a **million instructions per second**; one minute's work could take a person a lifetime |
| **Accuracy and reliability** | Work without tiring, on **electric impulse transmission**; repeat the same job with no decline in efficiency |
| **Memory** | Large inbuilt and auxiliary storage; retrieval in a few **nanoseconds** (1 nanosecond = 0.000000001 second) |
| **Integrity** | Ability to take in, store and obey a sequence of instructions, the **program**, written in a language the computer understands |
| **Versatility** | Communicates with other systems; presents **audio, visual and animation** |"""
            },
            {
                "title": "3. Components of a Computer System",
                "content": """**Hardware:** mechanical devices, machinery and electronic components; what can be **seen and touched**. **Software:** the unseen **instructions** *(OAS Reference, p510)*.

| Component | Parts | Function |
| :--- | :--- | :--- |
| **Central processing unit (CPU)** | Arithmetic logic unit, registers, control section, internal bus | The **brain**: stores data and instructions, processes data, controls the sequence of operations, issues commands, sends results to the output device |
| **Input devices** | **Keyboard** (principal), light pen, scanner, mouse (Fig 1) | Present information to the computer |
| **Internal memory** | **RAM** (Random Access Memory), **ROM** (Read Only Memory) | Storage |
| **External memory** | Floppy disk drive, CD-ROM, hard disk drive, magnetic tapes | Storage |
| **Output devices** | Monitor (visual display unit), printers | Display the results |

### Parts of the CPU *(p510)*

* **Arithmetic logic unit:** arithmetic and logical operations.
* **Registers:** store data and keep track of operations.
* **Control unit:** regulates and controls the operations.
* **Internal bus:** connects the units of the CPU with each other and with external components."""
            },
            {
                "title": "4. Uses of Computers in Orthodontics",
                "content": """*(OAS Reference, p512-513; lists read from the page images)*

| Administrative | Clinical | Other |
| :--- | :--- | :--- |
| a. Appointments and recalls | 1. Patient records: storage and retrieval | 1. Data base of survey information |
| b. Billing | 2. Patient evaluation, examination and treatment planning | 2. Continuing medical education |
| c. Accounting | 3. Patient motivation | 3. Reviewing of literature |
| d. Correspondence | 4. Appliance designing using **CAD, CAM** | 4. Research |
| e. Inventory control and supply orders | 5. Computerized imaging | 5. Case and conference presentations |
| f. Dental insurance claims | 6. **Computerized cephalometrics** | 6. Entertainment and family use |
| g. Document preparation, word processing | 7. **Computerized growth prediction** | - |
| h. Referral information | 8. Clinical diagnosis and treatment planning | - |
| i. Missed appointments follow up | - | - |"""
            },
            {
                "title": "5. Scheduling and the Electronic Dental Patient Record",
                "content": """**Computerized scheduling** *(OAS Reference, p513)*: replaces the paper appointment book; the receptionist finds available times and logs appointments on the computer.

**Electronic dental patient record (E.D.P.R.)** *(p513-514)*: digital storage of diagnostic information that can be **retrieved, duplicated, catalogued, transmitted and archived**. It is slowly replacing bulky paper records. Study models are bulky and heavy; computers with **video cameras** can copy radiographs, models, photographs and handwritten records. Storage of models as **holograms** exists, but is not commonly available (at the time of the book).

### Contents of the Record *(Fig 2, p512)*

* Name, age, sex, address and telephone number
* Chief complaint; medical and dental history
* Data from the clinical examination; diagnostic tests and results
* Photographs, radiographs and study models
* Diagnosis and treatment plan; patient progress
* Medical and dental laboratory prescriptions"""
            },
            {
                "title": "6. Practice Management, Patient Education and Imaging",
                "content": """*(OAS Reference, p514-516)*

| Use | What the Computer Does |
| :--- | :--- |
| **Practice management** | Reports on the nature of work done, the **cost effectiveness of time** spent on procedures and the dentist's productivity |
| **Patient education** | **Multimedia**: text, pictures, graphics, movies and sound; saves the dentist's time |
| **Case presentations** | Slides with text, colour, pictures and photographs; saves time, money and effort |
| **Dental imaging** | A small **intraoral camera** interfaced to the computer; images are viewed, edited, made into slides and printed. Effective for **record keeping and marketing**; manual photography is time consuming, laborious and expensive |
| **Digital cameras** | Intraoral and extraoral pictures on **memory cards**, without conventional film |"""
            },
            {
                "title": "7. Education, Research, Communication and Conclusion",
                "content": """*(OAS Reference, p517, p519-520)*

* **Continuing education:** journals and reference material on the **Internet and CD-ROM**; consultation with colleagues by **email**; multimedia publications with video, sound, **virtual reality** and animated simulations.
* **Research:** tabulation, data analysis and **statistical analysis**.
* **Communication and entertainment:** answering machine, fax, email, games, television, CD and movie player.
* **Conclusion:** immediate access to information, better communication, easier research and practice analysis; the reasonable cost recovers itself in a short time. The book calls the computer a **"Dream Machine"**."""
            },
            {
                "title": "8. Must-Draw Diagram: Components of a Computer System",
                "content": """Draw the CPU (arithmetic logic unit, register, control section) joined by the bus system to internal memory, external memory, input devices and output devices. View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Hardware versus Software (OAS Reference, p510)",
                "headers": ["Feature", "Hardware", "Software"],
                "rows": [
                    ["Nature", "Mechanical and electronic components", "Set of instructions"],
                    ["Can be seen and touched", "Yes", "No"],
                    ["Role", "Performs physical functions", "Makes the equipment work"]
                ]
            },
            {
                "title": "Administrative versus Clinical Applications (OAS Reference, p512-513)",
                "headers": ["Feature", "Administrative", "Clinical"],
                "rows": [
                    ["Aim", "Smooth running of the clinic", "Helps the dentist's professional practice"],
                    ["Examples", "Appointments, billing, accounting, inventory", "Records, cephalometrics, growth prediction, CAD and CAM"]
                ]
            }
        ],
        "must_draw": "Block diagram of a computer system: CPU, bus, internal and external memory, input and output devices.",
        "viva_questions": [
            "What is a computer? (Answer: An automatic electronic device that accepts data, performs operations as instructed and supplies the results [p509].)",
            "Data versus information? (Answer: Data are raw facts; information is data placed into a meaningful context [p509].)",
            "Five characteristics of a computer? (Answer: Speed, accuracy and reliability, memory, integrity, versatility [p510].)",
            "What is a program? (Answer: A sequence of instructions given to the computer [p510].)",
            "What is integrity? (Answer: The ability to take in and store a sequence of instructions to be obeyed [p510].)",
            "Parts of the CPU? (Answer: Arithmetic logic unit, registers, control section, internal bus [p510].)",
            "Principal input device? (Answer: Keyboard [p512].)",
            "Internal memory? (Answer: RAM and ROM [p512].)",
            "Output devices? (Answer: Monitor and printers [p512].)",
            "Three groups of uses in orthodontics? (Answer: Administrative, clinical and other [p512].)",
            "Name four clinical applications. (Answer: Record storage, computerized cephalometrics, growth prediction, appliance design with CAD and CAM [p512-513].)",
            "Expand E.D.P.R. (Answer: Electronic dental patient record [p513].)",
            "Advantage of electronic records? (Answer: They can be retrieved, duplicated, catalogued, transmitted and archived [p514].)",
            "What is multimedia? (Answer: Use of multiple media such as text, pictures, graphics, movies and sound in a presentation [p515].)",
            "How do digital cameras store images? (Answer: On memory cards, without photographic film [p516].)"
        ]
    },
    {
        "id": "misc_ch41_computerized_cephalometrics",
        "title": "Computerized Cephalometrics, Computer-Aided Diagnosis and Imaging",
        "badge": "Short Note Model",
        "category": "Miscellaneous",
        "reading_time": "10 min read",
        "key_points": [
            "Computerized cephalometry takes 10% of the time of manual registration and calculation (OAS Reference, p517).",
            "RMO (Rocky Mountain Orthodontics) was first, in the 1960's; its recent package is JOE (p517).",
            "PorDios: Institute of Orthodontic Computer Sciences, Denmark; digitizer, video or scanner; norms adjustable for ethnic groups (p518).",
            "Digi Graph: Dolphin Imaging Systems, USA; sonic digitizing, non-radiographic, 14 analyses (p518).",
            "Computer-aided diagnosis aids, but does not replace, the physician (p519).",
            "NMR: no ionizing radiation, no dye injection, images through bone (p519)."
        ],
        "clinical_pearl": "The word to remember for the Digi Graph is sound: a sonic probe touched to the skin replaces the radiograph, so cephalometric evaluation can be repeated without radiation (OAS Reference, p518).",
        "sections": [
            {
                "title": "1. Likely Exam Questions",
                "content": """### Likely Questions (Predicted - No Past University Papers in Workspace)
* **Long Essay:** Discuss computerized cephalometric systems.
* **Short Notes:** (a) Advantages of computerized cephalometrics; (b) Digi Graph; (c) PorDios; (d) Computer-aided diagnosis; (e) NMR.
* **Brief Answers:** (1) Expand JOE; (2) Which system is non-radiographic? (3) Which system is from Denmark? (4) Advantages of NMR over CAT; (5) Who first provided computer aided cephalometric diagnosis?"""
            },
            {
                "title": "2. Computerized Cephalometrics: Advantages",
                "content": """Manual measurement of angles and lines is **time consuming** and open to **human error**. Computerized cephalometry gives **reliability and speed**: it takes **10% of the time** of a normal manual registration and calculation *(OAS Reference, p517)*.

1. Easy **storage and retrieval** of tracings and values.
2. **Integration** with an office-management computerized system.
3. **Combination** of cephalometric data with other patient records."""
            },
            {
                "title": "3. RMO's Jiffy Orthodontic Evaluation and PorDios",
                "content": """### RMO's Jiffy Orthodontic Evaluation (JOE) *(OAS Reference, p517-518)*

* **RMO (Rocky Mountain Orthodontics)** was the first to provide computer aided cephalometric diagnosis, in the **1960's**.
* **JOE** generates tracings of **lateral or frontal** cephalograms using **Ricketts, Jarabak, Steiner, Sassouni and Grummons** analyses.
* Shows a **visual normal** for comparison, gives values in a logical order with **norms and deviation**, and lists an **orthodontic problem analysis**.

### PorDios (Purpose on Request Digitizer Input Output System) *(p518)*

* **Institute of Orthodontic Computer Sciences, Denmark**; user-friendly and easily changed to individual needs.
* Works with a **digitizer**, or a **video/scanner** to digitize X-rays.
* **Analyses:** Bjork, Burstone, Coben, Downs, McNamara, Ricketts and Steiner.
* Calculates **discrepancies from the norms**; norms can be changed for **ethnic groups**.
* **Languages:** English, French, German, Italian, Dutch, Spanish, Danish and Greek.
* **Double digitization** minimizes error and ensures validity.
* Prints on a matrix printer, laser printer or colour plotter; **import-export** facility; database file of the results."""
            },
            {
                "title": "4. Digi Graph",
                "content": """Product of **Dolphin Imaging Systems, USA**: a synthesis of **video imaging, computer technology and sonic digitizing** *(OAS Reference, p518; read from the page image)*.

| Feature | Detail |
| :--- | :--- |
| **Work station** | **5' x 3' x 7'** |
| **Nature** | **Non-invasive and non-radiographic**; can be repeated as often as necessary |
| **Method** | The **sonic digitizing probe** lightly touches the skin over a landmark and emits a **sound**, recorded by the **microphone** and monitored as **X, Y and Z co-ordinates** |
| **Functions** | Analyses (**14**), tracings, superimposition, **visual treatment objectives** |
| **Norms** | Adjusted for **age, sex, race and head size**, with standard deviations |
| **Storage** | Radiographs, tracings, cephalograms, photos and models on the hard disk |
| **Communication** | Improves it among clinician, patient and staff |

### Optional Components

1. **Consultation unit:** brings information into the operatory or office for viewing, comparison and visual treatment objectives.
2. **High-resolution video camera** with a telephoto lens for intra-oral views.
3. **Light box** for X-rays and a **study model holder** for video imaging.
4. **Camera and video printer** for copies of monitor information."""
            },
            {
                "title": "5. Computer-Aided Diagnosis",
                "content": """*(OAS Reference, p518-519)*

* **Aim:** a system that simulates the diagnostic abilities of the physician.
* **Can do:** construct a **differential diagnosis** from historical items, symptoms, physical signs and laboratory abnormalities.
* **Cannot do:** recognize **subcomponents of illness**, such as specific organ involvement or the **degree of severity**; reason or solve problems like the human mind.
* **Conclusion:** medicine remains an **art**; the computer is a tool to **aid, not replace**, the physician.

These statements describe the technology at the time of the book (2003)."""
            },
            {
                "title": "6. Medical Imaging",
                "content": """*(OAS Reference, p519)*

* Computers have advanced **X-rays, ultrasound and nuclear imaging**. Ultrasound is used for liver, biliary system, kidney, obstetrics and gynaecology, and for **cranio-facial pathologies**.
* **CAT scanner:** non-invasive information on the size, shape and health of major organs.
* **NMR (Nuclear Magnetic Resonance):** a newer, safer three-dimensional method.

### Advantages of NMR over CAT

* **Safety:** non-invasive, no **dye injection**, no **ionizing radiation**.
* Images **through bone**, showing hidden parts such as the **spinal cord**.
* Differentiates **blood, liver and muscle**; may in future distinguish benign from malignant tissue.

### How NMR Works

1. The patient is exposed to a **large magnetic field** and low-level **radiofrequency pulses**.
2. Charges of the nuclei produce a submicroscopic magnetic field, so the nuclei **align** with the external field.
3. The aligned nuclei are bombarded with **radio waves**.
4. The radio waves are turned off; the nuclei **relax** and **re-emit** the signals.
5. The scanner's computer converts the signals into **images**."""
            },
            {
                "title": "7. Must-Draw Diagram: Digi Graph and NMR",
                "content": """Draw the Digi Graph sequence (probe on the skin landmark, sound, microphone, X Y Z co-ordinates, monitor) and the NMR sequence (align, radio waves on, radio waves off, signal, image). View the interactive vector diagram in the **Diagrams & Spotters** tab."""
            }
        ],
        "comparisons": [
            {
                "title": "Computerized Cephalometric Systems (OAS Reference, p517-518)",
                "headers": ["Feature", "JOE", "PorDios", "Digi Graph"],
                "rows": [
                    ["Maker", "Rocky Mountain Orthodontics", "Institute of Orthodontic Computer Sciences, Denmark", "Dolphin Imaging Systems, USA"],
                    ["Input", "Lateral or frontal cephalograms", "Digitizer, video or scanner", "Sonic probe on the skin"],
                    ["Radiograph", "Cephalogram", "X-ray is digitized", "Not needed"],
                    ["Special point", "Visual normal and problem list", "Multilingual, double digitization", "14 analyses, adjusted norms"]
                ]
            },
            {
                "title": "CAT versus NMR (OAS Reference, p519)",
                "headers": ["Feature", "CAT", "NMR"],
                "rows": [
                    ["Principle", "Not described in the chapter", "Magnetic field and radio waves"],
                    ["Ionizing radiation and dye", "Listed as its disadvantage against NMR", "Not required"],
                    ["Imaging through bone", "NMR is superior to it", "Superior"]
                ]
            }
        ],
        "must_draw": "Digi Graph sequence; NMR sequence.",
        "viva_questions": [
            "How much time does computerized cephalometry take? (Answer: 10% of the time of manual registration and calculation [p517].)",
            "Three advantages of computerized cephalometrics? (Answer: Easy storage and retrieval, integration with office management, combination with other records [p517].)",
            "Who first provided computer aided cephalometric diagnosis? (Answer: Rocky Mountain Orthodontics, in the 1960's [p517].)",
            "Expand JOE. (Answer: Jiffy Orthodontic Evaluation [p517].)",
            "Analyses used by JOE? (Answer: Ricketts, Jarabak, Steiner, Sassouni and Grummons [p517].)",
            "Expand PorDios. (Answer: Purpose on Request Digitizer Input Output system [p518].)",
            "Where is PorDios from? (Answer: Institute of Orthodontic Computer Sciences, Denmark [p518].)",
            "Purpose of double digitization? (Answer: To minimize error and ensure validity [p518].)",
            "Who makes the Digi Graph? (Answer: Dolphin Imaging Systems, USA [p518].)",
            "Why is it special? (Answer: Non-invasive, non-radiographic analysis with a sonic digitizing probe [p518].)",
            "How many analyses can it do? (Answer: 14 [p518].)",
            "Can a computer replace the diagnostician? (Answer: No, it is only a tool to aid the physician [p519].)",
            "What can computer-aided diagnosis not recognize? (Answer: Subcomponents of illness and the degree of severity [p519].)",
            "Safety advantages of NMR? (Answer: Non-invasive, no dye injection, no ionizing radiation [p519].)",
            "Principle of NMR? (Answer: Nuclei aligned in a magnetic field are bombarded with radio waves and re-emit signals as they relax [p519].)"
        ]
    }
]
