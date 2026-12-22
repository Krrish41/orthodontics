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
    "occ_ch07_types_of_malocclusion": {
        "title": "Types of Malocclusion Explorer (OAS p81-87)",
        "types": [
            {
                "name": "Intra-arch Malocclusion",
                "badge": "Within One Arch",
                "hemodynamics": "Tipping | Displacement | Rotation | Transposition",
                "summary": "Variations in individual tooth position and malocclusions affecting a group of teeth within an arch, including spacing and crowding."
            },
            {
                "name": "Inter-arch Malocclusion",
                "badge": "Arch to Arch",
                "hemodynamics": "Sagittal | Vertical | Transverse",
                "summary": "Malrelation of dental arches to one another on bony bases that may be normally related: pre-normal and post-normal occlusion, deep bite and open bite, crossbite."
            },
            {
                "name": "Skeletal Malocclusion",
                "badge": "Bony Bases",
                "hemodynamics": "Size | Position | Relationship of Jaws",
                "summary": "Prognathism or retrognathism of one or both jaws (sagittal), narrow or wide jaws (transverse, crossbites) and vertical variations affecting lower facial height."
            }
        ]
    },
    "occ_ch07_angle_classification": {
        "title": "Angle's Classification Explorer (1899, OAS p87-94)",
        "types": [
            {
                "name": "Class I",
                "badge": "Normal Molar Relation",
                "hemodynamics": "MB Cusp in Buccal Groove | Normal Skeletal and Muscles",
                "summary": "Dental irregularities such as crowding, spacing, rotations or missing teeth; bimaxillary protrusion is most often placed here."
            },
            {
                "name": "Class II Division 1",
                "badge": "Proclined, Increased Overjet",
                "hemodynamics": "Lip Trap | Low Tongue | V-shaped Arch",
                "summary": "DB cusp of upper 6 in lower buccal groove; short hypotonic upper lip, hyperactive buccinator and mentalis, deep palate, convex profile."
            },
            {
                "name": "Class II Division 2",
                "badge": "Retroclined Centrals",
                "hemodynamics": "Deep Bite | Square Arch | Backward Closure",
                "summary": "Lingually inclined upper centrals with labially tipped laterals; normal perioral muscles; lower labial gingiva may be traumatized."
            },
            {
                "name": "Class III (True and Pseudo)",
                "badge": "Mesial Lower Molar",
                "hemodynamics": "MB Cusp Between Lower 6 and 7",
                "summary": "True: skeletal, genetic (large or forward mandible, small or retropositioned maxilla). Pseudo: postural or habitual forward closure from prematurities, early loss of deciduous posteriors or enlarged adenoids."
            }
        ]
    },
    "occ_ch07_other_classifications": {
        "title": "Other Classifications Explorer (OAS p94-98)",
        "types": [
            {
                "name": "Dewey",
                "badge": "Modification of Angle",
                "hemodynamics": "Class I: 5 Types | Class III: 3 Types",
                "summary": "Class I types: crowded anteriors, protrusive maxillary incisors, anterior crossbite, posterior crossbite, mesially drifted molar. Class III types 1-3 by incisor relation and crowding."
            },
            {
                "name": "Lischer",
                "badge": "Neutro / Disto / Mesio",
                "hemodynamics": "Plus Tooth-Position Terms",
                "summary": "Neutrocclusion, distocclusion, mesioclusion; buccocclusion, linguocclusion, supra- and infraocclusion, mesio-, disto-, trans-, axi- and torsiversion."
            },
            {
                "name": "Simon",
                "badge": "Craniometric, 3 Planes",
                "hemodynamics": "FH | Orbital | Mid-sagittal",
                "summary": "Attraction and abstraction (FH), protraction and retraction (orbital; Law of Canine), distraction and contraction (mid-sagittal)."
            },
            {
                "name": "Bennet and Ackerman-Profitt",
                "badge": "Etiology / Venn",
                "hemodynamics": "Classes I-III | Five Steps",
                "summary": "Bennet: local causes, developmental bone defects, arch and facial contour relationship. Ackerman-Profitt: alignment, profile, type, class, bite depth."
            }
        ]
    },
    "dx_ch11_diagnostic_aids_case_history": {
        "title": "Diagnostic Aids Explorer (OAS p133-139)",
        "types": [
            {
                "name": "Essential Diagnostic Aids",
                "badge": "All Cases",
                "hemodynamics": "Simple | No Expensive Equipment",
                "summary": "Case history, clinical examination, study models, periapical / bite wing / panoramic radiographs, facial photographs."
            },
            {
                "name": "Supplemental Diagnostic Aids",
                "badge": "Selected Cases",
                "hemodynamics": "Specialized Equipment",
                "summary": "Cephalometric, occlusal, lateral jaw and cone shift radiographs; EMG; hand-wrist radiographs; endocrine tests; BMR; diagnostic setup; occlusograms."
            },
            {
                "name": "Case History",
                "badge": "Patient and Parent",
                "hemodynamics": "Personal | Complaint | Medical | Dental | Pre/Post-natal | Family",
                "summary": "Chief complaint in the patient's own words; aspirin may impede tooth movement; forceps delivery can retard mandibular growth; skeletal Class II, III and clefts are inherited."
            },
            {
                "name": "Body Build",
                "badge": "General Examination",
                "hemodynamics": "Aesthetic | Pletoric | Athletic",
                "summary": "Thin with narrow arches, obese with large square arches, normal with normal arches; Sheldon: ectomorphic, mesomorphic, endomorphic."
            }
        ]
    },
    "dx_ch11_extraoral_intraoral_examination": {
        "title": "Extra-oral Examination Explorer (OAS p139-145)",
        "types": [
            {
                "name": "Head and Face Types",
                "badge": "Form",
                "hemodynamics": "Meso / Dolico / Brachycephalic | Meso / Eury / Leptoprosopic",
                "summary": "Dolicocephalic heads have narrow arches and brachycephalic heads broad arches; euryprosopic is broad and short, leptoprosopic long and narrow."
            },
            {
                "name": "Profile",
                "badge": "Two Lines",
                "hemodynamics": "Straight | Convex | Concave",
                "summary": "Forehead to soft tissue A and A to soft tissue pogonion; convex in Class II div 1, concave in Class III."
            },
            {
                "name": "Jaw Relationship",
                "badge": "Finger Test",
                "hemodynamics": "Max Base 2-3 mm Ahead",
                "summary": "Index finger on soft tissue A, middle on B: even (Class I), upwards (Class II), downwards (Class III)."
            },
            {
                "name": "Lips and Nasolabial Angle",
                "badge": "Soft Tissue",
                "hemodynamics": "Competent | Incompetent | Potentially Incompetent | Everted",
                "summary": "Nasolabial angle normally 110 degrees; reduced with proclined incisors or prognathic maxilla, increased with retrognathic maxilla or retroclined incisors."
            }
        ]
    },
    "dx_ch11_functional_examination": {
        "title": "Functional Examination Explorer (OAS p146-148)",
        "types": [
            {
                "name": "Rest Position and Freeway Space",
                "badge": "3 mm",
                "hemodynamics": "Phonetic | Command | Non-command",
                "summary": "Measured directly intra-orally (Vernier calipers), directly extra-orally (nose and chin marks) or indirectly (cephalograms, kinesiography)."
            },
            {
                "name": "Path of Closure",
                "badge": "Rest to Occlusion",
                "hemodynamics": "Forward | Backward | Lateral",
                "summary": "Forward in mild prenormalcy, backward in Class II div 2, lateral with prematurities and narrow maxilla."
            },
            {
                "name": "Respiration",
                "badge": "Nasal / Oral / Oro-nasal",
                "hemodynamics": "Mirror | Cotton | Water | Observation",
                "summary": "Mirror fogging side, cotton fluttering, ability to hold water, and dilation of external nares on inspiration."
            },
            {
                "name": "TMJ, Swallowing, Speech",
                "badge": "Function",
                "hemodynamics": "40-45 mm Opening | Infantile Swallow to 2 Years",
                "summary": "Persisting infantile swallow: tongue tip protrusion, perioral contraction, no molar contact; tongue thrusters lisp, cleft palate gives nasal tone."
            }
        ]
    },
    "dx_ch11_records_models_radiographs": {
        "title": "Diagnostic Records Explorer (OAS p148-156)",
        "types": [
            {
                "name": "Study Models and Set-up",
                "badge": "Plaster Records",
                "hemodynamics": "Gnathostatic | Kesling Set-up",
                "summary": "Accurate plaster reproductions; gnathostatic base trimmed to FH; set-up cut 3 mm apical to gingival margin and reset in red wax."
            },
            {
                "name": "Photographs and EMG",
                "badge": "Soft Tissue and Muscle",
                "hemodynamics": "3 Extra-oral Views | 85-90 mV",
                "summary": "Frontal, profile, oblique with FH parallel to floor; EMG with surface or needle electrodes for lip, mentalis, buccinator and temporalis activity."
            },
            {
                "name": "Intra-oral Radiographs",
                "badge": "IOPA, Bite Wing, Occlusal",
                "hemodynamics": "Paralleling Preferred",
                "summary": "IOPA for teeth and roots, bite wing for proximal caries and crestal bone, occlusal for impactions, supernumeraries and expansion effects."
            },
            {
                "name": "Extra-oral Radiographs",
                "badge": "OPG, Ceph, Hand-wrist",
                "hemodynamics": "Cephalostat With Ear Rods",
                "summary": "Panoramic for overall development, cephalograms (lateral, PA) for standardized analysis, hand-wrist for skeletal age."
            }
        ]
    },
    "dx_ch11_recent_advances_diagnostic_aids": {
        "title": "Recent Diagnostic Aids Explorer (OAS p156-160)",
        "types": [
            {
                "name": "Xeroradiography",
                "badge": "Carlson 1937",
                "hemodynamics": "Selenium Plate | Edge Enhancement",
                "summary": "Dry electrostatic process; image on Xerox opaque paper; positive or negative; plate reused up to 1000 times."
            },
            {
                "name": "Digi Graph",
                "badge": "No Radiation",
                "hemodynamics": "Sonic Digitizing | 14 Analyses",
                "summary": "Landmarks digitized on skin as X, Y, Z co-ordinates; independent of head position."
            },
            {
                "name": "MRI, Tomography, Subtraction",
                "badge": "Imaging",
                "hemodynamics": "Non-ionising | Fulcrum | Structured Noise Removed",
                "summary": "MRI useless in bony lesions; tomography blurs outside the layer; subtraction shows only what changed."
            },
            {
                "name": "Holography, Photocephalometry, Cine",
                "badge": "3-D, Soft Tissue, Motion",
                "hemodynamics": "Thomas 1978 | 240 Frames per Second",
                "summary": "Holograms store models and measure tooth movement; photographs superimposed on cephalograms with metallic markers; cineradiography records swallowing."
            }
        ]
    },
    "dx_ch12_cephalometrics_intro_errors": {
        "title": "Cephalometrics Basics Explorer (OAS p161-163, p177)",
        "types": [
            {
                "name": "History",
                "badge": "1895 | 1922 | 1931",
                "hemodynamics": "Roentgen | Paccini | Broadbent and Hofrath",
                "summary": "Craniometry on skulls of dead persons came first; Paccini placed subjects 2 m from the tube; the cephalostat came in 1931."
            },
            {
                "name": "Cephalostat",
                "badge": "5 Feet (152.4 cm)",
                "hemodynamics": "Ear Rods | Orbital Pointer | Forehead Clamp",
                "summary": "Ear rods stop horizontal movement, the orbital pointer on the lower border of the left orbit gives vertical stability, the forehead clamp supports the upper face."
            },
            {
                "name": "Projection Errors",
                "badge": "Magnification and Distortion",
                "hemodynamics": "Long Focus-Object | Midpoint of Dual Images",
                "summary": "Beams not parallel to all points magnify; bilateral structures give dual images; head rotation distorts - standardize orientation."
            },
            {
                "name": "Identification Errors",
                "badge": "Image, Definition, Bias",
                "hemodynamics": "Grids | Same Tracer | Double Blind",
                "summary": "Fast films, motion blur, scatter fog and poor contrast; poorly defined points like porion; operator variation and expectation bias."
            }
        ]
    },
    "dx_ch12_landmarks_planes": {
        "title": "Landmarks and Planes Explorer (OAS p163-167)",
        "types": [
            {
                "name": "Cranial Base Points",
                "badge": "S, N, Ba, Bo, Ar",
                "hemodynamics": "SN = Anterior Cranial Base",
                "summary": "Sella is a constructed midpoint of the pituitary fossa; nasion is on the fronto-nasal suture; basion at the anterior margin of the foramen magnum."
            },
            {
                "name": "Maxillary Points",
                "badge": "A, ANS, PNS, Ptm",
                "hemodynamics": "Subspinale | Palatal Plane",
                "summary": "Point A is deepest between ANS and the upper alveolar crest; PNS marks the distal limit of the maxilla; prosthion is supradentale."
            },
            {
                "name": "Mandibular Points",
                "badge": "B, Pog, Gn, Me, Go",
                "hemodynamics": "Supramentale | Constructed Go and Gn",
                "summary": "Gnathion is the most antero-inferior symphysis point, constructed from the Me-Pog line; gonion joins the ramal and mandibular planes."
            },
            {
                "name": "Planes",
                "badge": "Horizontal and Vertical",
                "hemodynamics": "SN | FH | Palatal | Occlusal | Mandibular | N-Pog | E",
                "summary": "Mandibular plane: tangent (Tweed), Go-Gn (Steiner), Go-Me (Downs); E plane joins soft tissue nose and chin."
            }
        ]
    },
    "dx_ch12_downs_analysis": {
        "title": "Downs Analysis Explorer (OAS p169-172)",
        "types": [
            {
                "name": "Facial Angle",
                "badge": "87.8 (82-95)",
                "hemodynamics": "N-Pog to FH",
                "summary": "Increases in skeletal Class III with prominent chin, decreases in skeletal Class II."
            },
            {
                "name": "Convexity and A-B",
                "badge": "0 and -4.6",
                "hemodynamics": "N-A-Pog | A-B to N-Pog",
                "summary": "Positive convexity = prominent maxillary base; A-B usually negative, may be positive in Class II."
            },
            {
                "name": "Mandibular Plane and Y Axis",
                "badge": "21.9 and 59 / 59.4",
                "hemodynamics": "MP to FH | S-Gn to FH",
                "summary": "Increased MP angle = vertical grower; Y axis above normal = vertical growth, below = horizontal growth."
            },
            {
                "name": "Dental Parameters",
                "badge": "9.3 | 135.4 | 14.5 | 1.4 | 2.7 mm",
                "hemodynamics": "Cant | Inter-incisal | L1-OP | L1-MP | U1-APog",
                "summary": "Inter-incisal angle falls in bimaxillary protrusion and Class II div 1, rises in Class II div 2."
            }
        ]
    },
    "dx_ch12_steiner_tweed_wits": {
        "title": "Steiner, Tweed and Wits Explorer (OAS p171-178)",
        "types": [
            {
                "name": "Steiner Skeletal",
                "badge": "SNA 82 | SNB 80 | ANB 2",
                "hemodynamics": "SN-GoGn 32 | Occlusal 14.5",
                "summary": "Large SNA = prognathic maxilla (Class II); large SNB = prognathic mandible (Class III); large ANB = Class II tendency."
            },
            {
                "name": "Steiner Dental and S Line",
                "badge": "22/4 | 25/4 | 131",
                "hemodynamics": "U1-NA | L1-NB | S Line",
                "summary": "Lips should touch the line from soft tissue chin to the middle of the nose 'S'; ahead = protrusive, behind = retrusive."
            },
            {
                "name": "Tweed Triangle",
                "badge": "25 | 90 | 65",
                "hemodynamics": "FMPA | IMPA | FMIA",
                "summary": "FH, mandibular plane and lower incisor axis; objectives are lower incisor position and prognosis."
            },
            {
                "name": "Wits Appraisal",
                "badge": "AO and BO",
                "hemodynamics": "Functional Occlusal Plane",
                "summary": "Males BO 1 mm ahead of AO, females coincide; Class II positive, Class III negative; used when ANB is unreliable."
            }
        ]
    },
    "dx_ch13_maturity_hand_wrist_anatomy": {
        "title": "Hand-Wrist Anatomy Explorer (OAS p179-182)",
        "types": [
            {
                "name": "Forearm Bones",
                "badge": "Radius and Ulna",
                "hemodynamics": "Radial and Ulnar Styloid",
                "summary": "Distal ends of radius and ulna; the radius epiphysis is staged in Bjork, Fishman and Hagg methods."
            },
            {
                "name": "Carpals",
                "badge": "8 Bones, 2 Rows",
                "hemodynamics": "Pisiform | Hook of Hamate",
                "summary": "Proximal: scaphoid, lunate, triquetral, pisiform; distal: trapezium, trapezoid, capitate, hamate; one primary centre each."
            },
            {
                "name": "Metacarpals and Phalanges",
                "badge": "5 + 14",
                "hemodynamics": "Equal | Capping | Fusion",
                "summary": "First metacarpal has its secondary centre proximally; thumb has two phalanges; phalanges ossify in three stages."
            },
            {
                "name": "Sesamoid",
                "badge": "Thumb",
                "hemodynamics": "Onset of Pubertal Spurt",
                "summary": "Small nodular bone in tendons at the thumb; ulnar sesamoid mineralization marks Bjork stage 4."
            }
        ]
    },
    "dx_ch13_hand_wrist_methods": {
        "title": "Hand-Wrist Methods Explorer (OAS p182-189)",
        "types": [
            {
                "name": "Greulich and Pyle",
                "badge": "Atlas",
                "hemodynamics": "Overall Match by Age and Sex",
                "summary": "Each atlas photograph represents a skeletal age; the patient's film is matched on an overall basis."
            },
            {
                "name": "Bjork, Grave and Brown",
                "badge": "9 Stages (Schopf 1978 ages)",
                "hemodynamics": "4 Onset | 5 Peak | 6 End | 9 Growth Ends",
                "summary": "Stage 1 about three years before peak; stage 5 capping in MP3, thumb proximal phalanx and radius."
            },
            {
                "name": "Singer and Fishman",
                "badge": "6 Stages | 11 SMIs",
                "hemodynamics": "1980 | 1982",
                "summary": "Singer stage 2 prepubertal suits Class II correction; Fishman uses thumb, third and fifth fingers and radius."
            },
            {
                "name": "Hagg and Taranger",
                "badge": "S, MP3, DP3, R",
                "hemodynamics": "Annual Films 6-18 Years",
                "summary": "Sesamoid at onset of PHV; DP3-I at end of PHV in all; R-IJ and R-J never before end of PHV."
            }
        ]
    },
    "dx_ch13_cervical_vertebrae_tooth_mineralization": {
        "title": "Cervical Vertebrae Stages Explorer (OAS p189-192)",
        "types": [
            {
                "name": "Initiation and Acceleration",
                "badge": "80-100% | 65-85%",
                "hemodynamics": "Flat Borders | C2-C3 Concavities",
                "summary": "Wedge shaped bodies become nearly rectangular as concavities start in C2 and C3."
            },
            {
                "name": "Transition",
                "badge": "25-65%",
                "hemodynamics": "Towards Peak Height Velocity",
                "summary": "Distinct concavities in C2 and C3, beginning in C4; rectangular bodies."
            },
            {
                "name": "Deceleration and Maturation",
                "badge": "10-25% | 5-10%",
                "hemodynamics": "Concavities in C2, C3, C4",
                "summary": "Bodies of C3 and C4 become square; concavities more accentuated."
            },
            {
                "name": "Completion and Teeth",
                "badge": "Little or None",
                "hemodynamics": "Chertkow Lower Canine",
                "summary": "Deep concavities, square or tall bodies; tooth mineralization methods by Chertkow and by Demirjian, Goldstein and Tanner."
            }
        ]
    },
    "dx_ch14_carey_ashley_howe": {
        "title": "Arch Length and Basal Width Explorer (OAS p193-195)",
        "types": [
            {
                "name": "Carey's Analysis",
                "badge": "Lower Cast",
                "hemodynamics": "Brass Wire | 5 to 5 Tooth Material",
                "summary": "Discrepancy = arch length minus tooth material; on the upper cast it is the arch perimeter analysis."
            },
            {
                "name": "Carey Inference",
                "badge": "2.5 | 5 mm",
                "hemodynamics": "Stripping | Extract 5s | Extract 4s",
                "summary": "0-2.5 mm proximal stripping; 2.5-5 mm second premolars; more than 5 mm first premolars."
            },
            {
                "name": "Ashley Howe Measurements",
                "badge": "TTM, PMD, PMBAW",
                "hemodynamics": "Canine Fossa | 8 mm Point",
                "summary": "PMBAW greater than PMD means expansion is possible; less means it is not."
            },
            {
                "name": "PMBAW %",
                "badge": "37 | 44",
                "hemodynamics": "PMBAW x 100 / TTM",
                "summary": "37 or less extraction; 44 or more non-extraction; 37-44 borderline."
            }
        ]
    },
    "dx_ch14_pont_linder_harth_korkhaus": {
        "title": "Arch Width Index Explorer (OAS p195-196)",
        "types": [
            {
                "name": "Pont (1909)",
                "badge": "/80 and /64",
                "hemodynamics": "S.I. of 4 Maxillary Incisors",
                "summary": "CPV = SI x 100 / 80; CMV = SI x 100 / 64."
            },
            {
                "name": "Measured Values",
                "badge": "MPV and MMV",
                "hemodynamics": "Distal Pits 4s | Mesial Pits 6s",
                "summary": "Measured less than calculated indicates the need for expansion."
            },
            {
                "name": "Linder Harth",
                "badge": "/85 and /64",
                "hemodynamics": "New Premolar Divisor",
                "summary": "Same method as Pont with CPV = SI x 100 / 85."
            },
            {
                "name": "Korkhaus",
                "badge": "Incisor Depth",
                "hemodynamics": "Inter-premolar Midpoint to Incisors",
                "summary": "Uses the Linder Harth formula; longer distance = proclined, shorter = retroclined upper anteriors."
            }
        ]
    },
    "dx_ch14_bolton_mixed_dentition": {
        "title": "Tooth Size and Mixed Dentition Explorer (OAS p196-198)",
        "types": [
            {
                "name": "Bolton Overall",
                "badge": "91.3%",
                "hemodynamics": "Md 12 x 100 / Mx 12",
                "summary": "Below: maxillary excess; above: mandibular excess."
            },
            {
                "name": "Bolton Anterior",
                "badge": "77.2%",
                "hemodynamics": "Md 6 x 100 / Mx 6",
                "summary": "Below: maxillary anterior excess; above: mandibular anterior excess."
            },
            {
                "name": "Moyers",
                "badge": "75% Level",
                "hemodynamics": "Four Lower Incisors Predict 3, 4, 5",
                "summary": "Predicted width greater than space from lateral incisor to first molar means crowding."
            },
            {
                "name": "Radiographic Method",
                "badge": "Y1 = X1 x Y2 / X2",
                "hemodynamics": "Cast Plus Radiograph",
                "summary": "Corrects radiographic distortion using an erupted tooth measured on both cast and film."
            }
        ]
    },
    "biomech_ch15_physiologic_histology_tooth_movement": {
        "title": "Tissue Response Explorer (OAS p199-203)",
        "types": [
            {
                "name": "Physiologic Movement",
                "badge": "3 Types",
                "hemodynamics": "Eruption | Drift | Mastication",
                "summary": "Mesial and occlusal drift from wear; masticatory loads of 1-50 kg in cycles of one second or less."
            },
            {
                "name": "Mild Force: Pressure Side",
                "badge": "PDL to 1/3rd",
                "hemodynamics": "Osteoclasts in Howship's Lacunae",
                "summary": "Increased vascularity, frontal resorption of the adjacent alveolar plate."
            },
            {
                "name": "Mild Force: Tension Side",
                "badge": "PDL Stretched",
                "hemodynamics": "Osteoblasts Lay Osteoid",
                "summary": "Osteoid next to the lamina dura matures to woven bone; secondary remodeling keeps plate thickness."
            },
            {
                "name": "Extreme Force",
                "badge": "Hyalinization",
                "hemodynamics": "Vessels Occluded / Torn",
                "summary": "Undermining (rearward) resorption, tooth loosened, pain and gingival hyperemia."
            }
        ]
    },
    "biomech_ch15_optimum_force_hyalinization_phases": {
        "title": "Force and Phase Explorer (OAS p203-206)",
        "types": [
            {
                "name": "Optimum Force",
                "badge": "20-26 gm/sq cm",
                "hemodynamics": "Capillary Pulse Pressure",
                "summary": "Oppenheim and Schwarz; rapid movement, minimal lag, vitality kept, frontal resorption."
            },
            {
                "name": "Initial Phase",
                "badge": "0.4-0.9 mm",
                "hemodynamics": "About One Week",
                "summary": "Displacement in PDL space and bone bending; light and heavy forces displace equally."
            },
            {
                "name": "Lag Phase",
                "badge": "2-3 weeks",
                "hemodynamics": "Up to 10 Weeks",
                "summary": "Hyalinized tissue must be removed; longer with heavy force, dense bone, age."
            },
            {
                "name": "Post Lag Phase",
                "badge": "Direct Resorption",
                "hemodynamics": "Rapid Movement",
                "summary": "Osteoclasts over a large surface resorb bone facing the PDL."
            }
        ]
    },
    "biomech_ch15_theories_tooth_movement": {
        "title": "Theories of Tooth Movement Explorer (OAS p206-208)",
        "types": [
            {
                "name": "Pressure Tension",
                "badge": "Schwarz 1932",
                "hemodynamics": "Oppenheim 1911 First Studied",
                "summary": "Pressure areas resorb, tension areas deposit."
            },
            {
                "name": "Fluid Dynamic",
                "badge": "Bien",
                "hemodynamics": "Squeeze Film Effect",
                "summary": "Vascular stenosis and aneurysms lower oxygen and release blood gases favouring resorption."
            },
            {
                "name": "Bone Bending",
                "badge": "Farrar 1876",
                "hemodynamics": "Interseptal Walls Deform",
                "summary": "First suggested bending of alveolar bone as the mechanism."
            },
            {
                "name": "Piezoelectric",
                "badge": "- Deposit / + Resorb",
                "hemodynamics": "Concave vs Convex",
                "summary": "Quick decay of the signal; reverse flow on release."
            }
        ]
    },
    "biomech_ch15_bone_deposition_resorption_biochemistry": {
        "title": "Bone Cell and Messenger Explorer (OAS p208-212)",
        "types": [
            {
                "name": "Osteoblast",
                "badge": "Tension Side",
                "hemodynamics": "Precursor -> G1 -> G2 -> Osteoblast",
                "summary": "Osteoid, then bundle bone, then lamellated bone."
            },
            {
                "name": "Osteoclast",
                "badge": "12+ Nuclei",
                "hemodynamics": "Ruffled Border",
                "summary": "Decalcification (citric, lactic acid, H+), Cathepsin B-1, transport of products."
            },
            {
                "name": "First Messengers",
                "badge": "Extra-cellular",
                "hemodynamics": "PTH | Prostaglandins | Substance P | VIP",
                "summary": "Bind receptors on target cells."
            },
            {
                "name": "Second Messengers",
                "badge": "Intra-cellular",
                "hemodynamics": "cAMP | cGMP | Calcium",
                "summary": "Initiate formation of osteoclasts and osteoblasts."
            }
        ]
    },
    "biomech_ch16_force_couple_resistance_moment": {
        "title": "Force System Explorer (OAS p213-216)",
        "types": [
            {
                "name": "Force",
                "badge": "Vector, grams",
                "hemodynamics": "Magnitude | Direction | Point",
                "summary": "A push or a pull that changes or tends to change a body's state of rest or motion."
            },
            {
                "name": "Couple",
                "badge": "Pure Rotation",
                "hemodynamics": "Equal, Opposite, Non-collinear",
                "summary": "Clinically used to correct rotations."
            },
            {
                "name": "Centre of Resistance",
                "badge": "1/3-1/2 of Root",
                "hemodynamics": "Multi-root: 1-2 mm Below Furcation",
                "summary": "Moves apically with longer roots, coronally with higher alveolar crest."
            },
            {
                "name": "Moment",
                "badge": "gm mm",
                "hemodynamics": "Force x Perpendicular Distance",
                "summary": "100 g at 10 mm = 1000 gm mm."
            },
            {
                "name": "Centre of Rotation",
                "badge": "Variable",
                "hemodynamics": "Apex | Infinity | Incisal Edge",
                "summary": "Controlled tipping at apex; translation at infinity; torquing at incisal edge."
            }
        ]
    },
    "biomech_ch16_types_tooth_movement_force": {
        "title": "Tooth Movement and Force Type Explorer (OAS p216-220)",
        "types": [
            {
                "name": "Pure Translation",
                "badge": "Force via CRes",
                "hemodynamics": "Intrusion | Extrusion | Bodily",
                "summary": "All points move an equal distance in the same direction."
            },
            {
                "name": "Pure Rotation",
                "badge": "CRot = CRes",
                "hemodynamics": "Transverse | Long-axis",
                "summary": "Produced by a couple; tipping and torquing are transverse rotations."
            },
            {
                "name": "Continuous Force",
                "badge": "Light Wire",
                "hemodynamics": "Flexible, Low Activation",
                "summary": "Decreases little between visits; direct resorption."
            },
            {
                "name": "Intermittent Force",
                "badge": "Removable Plate",
                "hemodynamics": "Stiff, Activation x2",
                "summary": "Decays to zero before next visit; undermining resorption then repair."
            },
            {
                "name": "Interrupted Force",
                "badge": "200-300 g",
                "hemodynamics": "10-14 Hours a Day",
                "summary": "Night-time extra-oral appliance; heavy, no decay, adequate rest."
            }
        ]
    },
    "biomech_ch17_anchorage_sources_classification": {
        "title": "Anchorage Source Explorer (OAS p221-223)",
        "types": [
            {
                "name": "Teeth",
                "badge": "Root Form",
                "hemodynamics": "Round | Flat | Triangular",
                "summary": "Triangular roots (canines, upper incisors) resist most; ankylosed teeth are excellent anchors."
            },
            {
                "name": "Bone and Muscle",
                "badge": "Intra-oral",
                "hemodynamics": "Alveolar | Basal | Musculature",
                "summary": "Palate and lingual mandible; hypertonic lip used via a lip bumper."
            },
            {
                "name": "Cranium and Neck",
                "badge": "Extra-oral",
                "hemodynamics": "Occipital / Parietal | Cervical",
                "summary": "Head gear with face bow restricts maxilla or distalizes; cervical head gear."
            },
            {
                "name": "Facial Bones",
                "badge": "Reverse Headgear",
                "hemodynamics": "Forehead and Chin",
                "summary": "Face mask to protract the maxilla."
            }
        ]
    },
    "biomech_ch17_types_reinforcement_planning": {
        "title": "Anchorage Type and Demand Explorer (OAS p223-228)",
        "types": [
            {
                "name": "Simple",
                "badge": "Resists Tipping",
                "hemodynamics": "Root Area x2",
                "summary": "More teeth engaged than moved; palatal premolar pushed buccally with a screw."
            },
            {
                "name": "Stationary",
                "badge": "Resists Bodily",
                "hemodynamics": "Greater Than Simple",
                "summary": "Force tends to displace the anchor unit bodily."
            },
            {
                "name": "Reciprocal",
                "badge": "Equal and Opposite",
                "hemodynamics": "Diastema | Crossbite | Expansion",
                "summary": "Two units of equal value moved in opposite directions."
            },
            {
                "name": "Reinforced",
                "badge": "More Than One Type",
                "hemodynamics": "Headgear | Inclined Plane | TPA",
                "summary": "Sved appliance adds incisal capping to the inclined plane."
            },
            {
                "name": "Anchorage Demand",
                "badge": "1/4 | 1/2",
                "hemodynamics": "Maximum | Moderate | Minimum",
                "summary": "Space lost: not more than 1/4; 1/4 to 1/2; more than 1/2."
            }
        ]
    },
    "biomech_ch18_age_factor": {
        "title": "Age Factor Explorer (OAS p229-232)",
        "types": [
            {
                "name": "Transient Malocclusions",
                "badge": "Self-correcting",
                "hemodynamics": "Gum Pad Open Bite | Spacing | Deep Bites",
                "summary": "Also flush terminal plane and ugly duckling stage; need no treatment."
            },
            {
                "name": "Early Treatment",
                "badge": "Catch Them Young",
                "hemodynamics": "Growth Modification | Interception",
                "summary": "Natural mesial and occlusal forces harnessed; less psychological distress."
            },
            {
                "name": "Late Treatment",
                "badge": "Growth Ceased",
                "hemodynamics": "Tooth Movement | Surgery",
                "summary": "Orthognathic cases after growth; compromise on function, esthetics, stability."
            },
            {
                "name": "Adult Tooth Movement",
                "badge": "Slower",
                "hemodynamics": "Narrow Foramen | Dense Bone",
                "summary": "Risk of non-vitality, root resorption, ankylosis; poor anchorage of perio teeth."
            }
        ]
    },
    "prev_ch19_preventive_procedures": {
        "title": "Preventive Procedure Explorer (OAS p233-237)",
        "types": [
            {
                "name": "Parent Education",
                "badge": "Before Birth",
                "hemodynamics": "Nutrition | Nursing | Nipple",
                "summary": "Physiologic nipple permits suckling; avoid prolonged pacifier use."
            },
            {
                "name": "Caries Control",
                "badge": "Arch Length",
                "hemodynamics": "Bitewing | Restore",
                "summary": "Proximal caries lets adjacent teeth move into the space."
            },
            {
                "name": "Shedding Time Table",
                "badge": "3 Months",
                "hemodynamics": "Quadrant vs Quadrant",
                "summary": "Delay: retained roots, supernumerary, cyst, overhang, fibrosis, ankylosis."
            },
            {
                "name": "Ankylosed Tooth",
                "badge": "No PDL",
                "hemodynamics": "Submerged | Surgical Removal",
                "summary": "Does not resorb; blocks or deflects the permanent tooth."
            },
            {
                "name": "Frenal Attachments",
                "badge": "Blanch Test",
                "hemodynamics": "Diastema | Tongue Tie",
                "summary": "Interdental bone notching on a periapical film confirms a thick frenum."
            },
            {
                "name": "Locked First Molar",
                "badge": "Distal Slicing",
                "hemodynamics": "Deciduous Second Molar",
                "summary": "Prominent distal bulge prevents eruption of the 6."
            }
        ]
    },
    "prev_ch19_space_maintainers_classification_removable": {
        "title": "Space Maintainer Classification Explorer (OAS p238-240)",
        "types": [
            {
                "name": "Hitchcock",
                "badge": "5 Groups",
                "hemodynamics": "Removable / Fixed | Bands | Function",
                "summary": "Also active or passive, and combinations."
            },
            {
                "name": "Thurow",
                "badge": "3 Groups",
                "hemodynamics": "Removable | Complete Arch | Individual",
                "summary": "Complete arch: lingual arch, extra-oral anchorage."
            },
            {
                "name": "Hinrichsen Fixed",
                "badge": "Class I and II",
                "hemodynamics": "Bar, Loop, Pontic, Lingual Arch | Cantilever",
                "summary": "Class II: distal shoe, band and loop."
            },
            {
                "name": "Acrylic Partial Denture",
                "badge": "Removable",
                "hemodynamics": "Multiple Extractions",
                "summary": "Adjustable for erupting teeth; clasps on deciduous canines and molars."
            },
            {
                "name": "Complete Denture",
                "badge": "Pre-school Child",
                "hemodynamics": "Rampant Caries",
                "summary": "Posterior border at the mesial surface of the unerupted 6."
            },
            {
                "name": "Removable Distal Shoe",
                "badge": "Immediate",
                "hemodynamics": "Acrylic Extension Into Alveolus",
                "summary": "Deciduous second molar lost shortly before eruption of the 6."
            }
        ]
    },
    "prev_ch19_fixed_space_maintainers_planning": {
        "title": "Fixed Space Maintainer Explorer (OAS p241-243)",
        "types": [
            {
                "name": "Band and Loop",
                "badge": "Single Posterior Tooth",
                "hemodynamics": "Unilateral",
                "summary": "Band on the distal tooth; loop touches the mesial tooth."
            },
            {
                "name": "Crown and Loop",
                "badge": "Damaged Abutment",
                "hemodynamics": "Carious | Hypoplastic | Pulpotomized",
                "summary": "Stainless steel crown replaces the band."
            },
            {
                "name": "Lingual Arch",
                "badge": "Most Effective, Lower",
                "hemodynamics": "Multiple Primary Molars",
                "summary": "Prevents molar drift and lingual collapse of incisors."
            },
            {
                "name": "Nance Holding Arch",
                "badge": "Acrylic Button",
                "hemodynamics": "0.036 inch Wire",
                "summary": "Does not touch the anterior teeth."
            },
            {
                "name": "Transpalatal Arch",
                "badge": "One Side Intact",
                "hemodynamics": "6 to 6",
                "summary": "Best when several teeth are missing on one side only."
            },
            {
                "name": "Distal Shoe",
                "badge": "Intra-alveolar",
                "hemodynamics": "Roche",
                "summary": "Guides the unerupted first permanent molar."
            }
        ]
    },
    "prev_ch20_interceptive_serial_extraction": {
        "title": "Serial Extraction Explorer (OAS p246-251)",
        "types": [
            {
                "name": "Rationale",
                "badge": "2 Principles",
                "hemodynamics": "Tooth Material | Physiologic Movement",
                "summary": "Teeth move naturally towards an extraction space."
            },
            {
                "name": "Indication",
                "badge": "5-7 mm",
                "hemodynamics": "Class I | Straight Profile",
                "summary": "Arch length deficiency is the most important indication."
            },
            {
                "name": "Contra-indication",
                "badge": "Skeletal II / III",
                "hemodynamics": "Spacing | Open / Deep Bite | Diastema",
                "summary": "Also oligodontia, dilaceration, carious 6, mild deficiency."
            },
            {
                "name": "Dewel",
                "badge": "3 Steps",
                "hemodynamics": "C | D | 4",
                "summary": "8-9 years, a year later, then the erupting first premolar."
            },
            {
                "name": "Tweed",
                "badge": "2 Steps",
                "hemodynamics": "D | 4 + C",
                "summary": "Starts around 8 years; Nance is similar."
            },
            {
                "name": "Risks",
                "badge": "2-3 Years",
                "hemodynamics": "Tongue Thrust | Deep Bite | Ditching",
                "summary": "Fixed therapy usually needed to finish."
            }
        ]
    },
    "prev_ch20_crossbite_habits_space_regaining": {
        "title": "Crossbite, Habit and Regainer Explorer (OAS p251-254)",
        "types": [
            {
                "name": "Dento-alveolar Crossbite",
                "badge": "Single Tooth",
                "hemodynamics": "Tongue Blade | Catalan | Z Spring",
                "summary": "Caused by over-retained deciduous teeth. Double cantilever spring with posterior bite plate."
            },
            {
                "name": "Functional Crossbite",
                "badge": "Pseudo Class III",
                "hemodynamics": "Occlusal Prematurity",
                "summary": "Remove the prematurity."
            },
            {
                "name": "Skeletal Crossbite",
                "badge": "Growth",
                "hemodynamics": "Myofunctional | Orthopaedic",
                "summary": "Maxillary deficiency or mandibular prognathism."
            },
            {
                "name": "Thumb Sucking",
                "badge": "Beyond 3 1/2 - 4 Years",
                "hemodynamics": "Habit Breaker",
                "summary": "Normal up to 2 1/2 - 3 years."
            },
            {
                "name": "Mouth Breathing",
                "badge": "Obstructive / Habitual",
                "hemodynamics": "Remove Cause | Vestibular Screen",
                "summary": "Lowered mandible and tongue posture."
            },
            {
                "name": "Space Regainers",
                "badge": "Before 7 Erupts",
                "hemodynamics": "Gerber | Jack Screw | Cantilever Spring",
                "summary": "Move the first molar distally."
            }
        ]
    },
    "prev_ch20_exercises_skeletal_interception_barriers": {
        "title": "Exercise and Growth Modulation Explorer (OAS p254-256)",
        "types": [
            {
                "name": "Lip Exercises",
                "badge": "Lip Seal",
                "hemodynamics": "Paper | Water | Button | Tug of War",
                "summary": "Button of 1 1/2 inch diameter."
            },
            {
                "name": "Tongue Exercises",
                "badge": "5/16 inch Elastic",
                "hemodynamics": "One Elastic | Hold | Two Elastic",
                "summary": "Hold pull stretches the lingual frenum."
            },
            {
                "name": "Skeletal Class II",
                "badge": "Headgear",
                "hemodynamics": "Myofunctional Appliance",
                "summary": "Restrict the maxilla, promote the mandible."
            },
            {
                "name": "Skeletal Class III",
                "badge": "Chin Cup",
                "hemodynamics": "FR III | Face Mask",
                "summary": "Restrict the mandible, promote the maxilla."
            },
            {
                "name": "Surgical Exposure",
                "badge": "2 Weeks",
                "hemodynamics": "Soft Tissue | Bone",
                "summary": "Expose the greatest diameter of the crown."
            }
        ]
    },
    "space_ch21_methods_proximal_stripping": {
        "title": "Space Gaining Method Explorer (OAS p257-264)",
        "types": [
            {
                "name": "Proximal Stripping",
                "badge": "0 - 2.5 mm",
                "hemodynamics": "50% of Enamel at Most",
                "summary": "Strips, safe sided discs or tapered burs; fluoride afterwards."
            },
            {
                "name": "Expansion",
                "badge": "Non-invasive",
                "hemodynamics": "Skeletal | Dento-alveolar",
                "summary": "Constricted arch or crossbite."
            },
            {
                "name": "Extraction",
                "badge": "Premolars",
                "hemodynamics": "Crowding | Proclination",
                "summary": "Canines and upper incisors are usually spared."
            },
            {
                "name": "Uprighting",
                "badge": "Tipped Molar",
                "hemodynamics": "Spring | Space Regainer",
                "summary": "Tipped molars occupy more space."
            },
            {
                "name": "Derotation",
                "badge": "Force Couple",
                "hemodynamics": "Fixed Appliance",
                "summary": "Rotated posterior teeth occupy more space."
            },
            {
                "name": "Proclination",
                "badge": "Retroclined Anteriors",
                "hemodynamics": "Profile Must Allow",
                "summary": "Gains arch length."
            }
        ]
    },
    "space_ch21_molar_distalization": {
        "title": "Molar Distalization Explorer (OAS p261-263)",
        "types": [
            {
                "name": "Head Gear",
                "badge": "Extra-oral",
                "hemodynamics": "Cervical | Cranial",
                "summary": "Inner bow in buccal tubes, outer bow to head cap or neck strap; intermittent."
            },
            {
                "name": "Sagittal Appliance",
                "badge": "Jack Screw",
                "hemodynamics": "One Tooth at a Time",
                "summary": "Adam's clasps; screw parallel to the occlusal plane."
            },
            {
                "name": "Magnets",
                "badge": "Repelling",
                "hemodynamics": "Nance Holding Arch",
                "summary": "On the molar and the tooth anterior to it."
            },
            {
                "name": "Jones Jig",
                "badge": "Open Coil",
                "hemodynamics": "Nickel Titanium | Nance Button",
                "summary": "Compressed between molar and anterior segment."
            },
            {
                "name": "Pendulum",
                "badge": "Helix",
                "hemodynamics": "Modified Nance Button",
                "summary": "Wire ends engaged into palatal sleeves on the molars."
            }
        ]
    },
    "space_ch22_rme_indications_effects": {
        "title": "Rapid Maxillary Expansion Explorer (OAS p265-273)",
        "types": [
            {
                "name": "Anatomy",
                "badge": "Mid-palatal Suture",
                "hemodynamics": "Sphenoid | Zygomatic Buttress",
                "summary": "Intermaxillary plus interpalatine sutures; start before ossification."
            },
            {
                "name": "Indications",
                "badge": "Posterior Crossbite",
                "hemodynamics": "Class III | Cleft | Face Mask",
                "summary": "Also nasal stenosis and other medical indications."
            },
            {
                "name": "Contraindications",
                "badge": "Ossified Suture",
                "hemodynamics": "Single Tooth | Vertical Grower",
                "summary": "Also asymmetry, poor co-operation, weak periodontium."
            },
            {
                "name": "Suture Opening",
                "badge": "Triangular",
                "hemodynamics": "Up to 10 mm",
                "summary": "Widest at the incisors and towards the oral cavity."
            },
            {
                "name": "Teeth",
                "badge": "Diastema",
                "hemodynamics": "Half the Screw Opening",
                "summary": "Closes in 3 to 5 months; posterior teeth tip buccally."
            },
            {
                "name": "Nose and Mandible",
                "badge": "45 - 60%",
                "hemodynamics": "Down and Back Rotation",
                "summary": "Nasal resistance falls; mandibular plane angle rises slightly."
            }
        ]
    },
    "space_ch22_rme_appliances_activation": {
        "title": "Rapid Expander Explorer (OAS p269-274)",
        "types": [
            {
                "name": "Derichsweiler",
                "badge": "Tooth and Tissue",
                "hemodynamics": "Wire Tags",
                "summary": "Tags in a split acrylic plate with a central screw."
            },
            {
                "name": "Hass",
                "badge": "Tooth and Tissue",
                "hemodynamics": "1.2 mm Wire",
                "summary": "Buccal and lingual wires; acrylic stays off the rugae."
            },
            {
                "name": "Isaacson",
                "badge": "Tooth Borne",
                "hemodynamics": "MINNE Expander",
                "summary": "Coil spring compressed by a nut between lingual flanges."
            },
            {
                "name": "Hyrax",
                "badge": "Tooth Borne",
                "hemodynamics": "Hygienic Rapid Expander",
                "summary": "Heavy gauge wire arms soldered to the bands."
            },
            {
                "name": "Bonded",
                "badge": "Splints",
                "hemodynamics": "Silver-copper | Acrylic",
                "summary": "Bonded with glass ionomer or other adhesive after etching."
            },
            {
                "name": "Activation",
                "badge": "0.18 mm per Turn",
                "hemodynamics": "Timms | Zimring and Isaacson",
                "summary": "Retain not less than 3 - 6 months."
            }
        ]
    },
    "space_ch22_slow_expansion": {
        "title": "Slow Expansion Explorer (OAS p274-276)",
        "types": [
            {
                "name": "Principle",
                "badge": "0.5-1 mm / Week",
                "hemodynamics": "2-4 Pounds | 2-5 Months",
                "summary": "More physiologic; lesser chance of relapse."
            },
            {
                "name": "Jack Screw",
                "badge": "Smaller Pitch",
                "hemodynamics": "Removable Plate",
                "summary": "Spread out activation schedule."
            },
            {
                "name": "Coffin Spring",
                "badge": "1.25 mm Omega",
                "hemodynamics": "Removable",
                "summary": "Pulled apart manually or with three prong pliers."
            },
            {
                "name": "Quad Helix",
                "badge": "0.038 inch",
                "hemodynamics": "Four Helices",
                "summary": "Expands the arch and rotates molars."
            },
            {
                "name": "Fixed Mechanotherapy",
                "badge": "Mild Expansion",
                "hemodynamics": "Expanded Arch Wire | TPA",
                "summary": "Quad helix may be added."
            }
        ]
    },
    "space_ch23_extraction_need_controversy": {
        "title": "Extraction Need Explorer (OAS p277-279)",
        "types": [
            {
                "name": "Angle",
                "badge": "Non-extraction",
                "hemodynamics": "32 Teeth | Expansion",
                "summary": "Every patient treated with expansion of arches."
            },
            {
                "name": "Case",
                "badge": "Extraction",
                "hemodynamics": "Esthetics | Stability",
                "summary": "Expansion alone is unsatisfactory in the long term for many."
            },
            {
                "name": "Tweed",
                "badge": "Late 1940's",
                "hemodynamics": "Four First Premolars",
                "summary": "Post-treatment occlusion more stable."
            },
            {
                "name": "Class I",
                "badge": "Both Arches",
                "hemodynamics": "Growth Pattern Kept",
                "summary": "Sagittal relation is already normal."
            },
            {
                "name": "Class II",
                "badge": "Upper Arch",
                "hemodynamics": "Restrain Maxilla",
                "summary": "Both arches if lower crowding or molars not in full Class II."
            },
            {
                "name": "Class III",
                "badge": "Lower or Both",
                "hemodynamics": "Restrain Mandible",
                "summary": "Avoid extraction in the upper arch."
            }
        ]
    },
    "space_ch23_choice_incisors_canines_premolars": {
        "title": "Tooth Choice Explorer (OAS p280-284)",
        "types": [
            {
                "name": "Upper Incisors",
                "badge": "Rarely",
                "hemodynamics": "Impacted | Malformed | Dilacerated",
                "summary": "Missing lateral: the other may go for symmetry."
            },
            {
                "name": "Lower Incisors",
                "badge": "Avoid",
                "hemodynamics": "Inter-canine Width Falls",
                "summary": "Accept in blocked out, poor prognosis, fanning or mild Class III cases."
            },
            {
                "name": "Canines",
                "badge": "Not Frequent",
                "hemodynamics": "Face Flattens",
                "summary": "Ectopic, impacted or out of arch."
            },
            {
                "name": "First Premolars",
                "badge": "Most Common",
                "hemodynamics": "Moderate to Severe",
                "summary": "Strong posterior anchorage for retraction."
            },
            {
                "name": "Second Premolars",
                "badge": "4-5 mm",
                "hemodynamics": "Mild Crowding | Open Bite",
                "summary": "Posterior teeth move forward."
            }
        ]
    },
    "space_ch23_molars_balancing_compensating": {
        "title": "Molar and Paired Extraction Explorer (OAS p284-287)",
        "types": [
            {
                "name": "First Molar",
                "badge": "Uncommon",
                "hemodynamics": "Gross Caries | Open Bite",
                "summary": "Little incisor space; bite deepens; neighbours tip."
            },
            {
                "name": "Wilkinson",
                "badge": "8 1/2 - 9 1/2 Years",
                "hemodynamics": "Four First Molars",
                "summary": "Based on caries susceptibility; anchorage is lost."
            },
            {
                "name": "Second Molar",
                "badge": "30 Degrees",
                "hemodynamics": "Third Molar | Second Premolar",
                "summary": "Also helps distalization and open bite."
            },
            {
                "name": "Third Molar",
                "badge": "No Usable Space",
                "hemodynamics": "Impacted | Malformed",
                "summary": "Role in late crowding is not confirmed."
            },
            {
                "name": "Balancing",
                "badge": "Same Arch",
                "hemodynamics": "Opposite Side",
                "summary": "Protects the midline."
            },
            {
                "name": "Compensating",
                "badge": "Opposite Jaw",
                "hemodynamics": "Buccal Occlusion",
                "summary": "Usual in Class I."
            }
        ]
    },
    "appl_ch24_general_concepts": {
        "title": "Appliance Type Explorer (OAS p289-293)",
        "types": [
            {
                "name": "Mechanical Removable",
                "badge": "Tipping Only",
                "hemodynamics": "Springs | Elastics | Screws",
                "summary": "Hawley's appliance with Z springs; expansion plate with screw."
            },
            {
                "name": "Mechanical Fixed",
                "badge": "All Movements",
                "hemodynamics": "Bodily | Rotation | Intrusion",
                "summary": "Hyrax expander, quad helix; removed only by the operator."
            },
            {
                "name": "Myofunctional Removable",
                "badge": "Loose Fitting",
                "hemodynamics": "Oro-facial Muscle Force",
                "summary": "Activator; used for growth modification."
            },
            {
                "name": "Myofunctional Fixed",
                "badge": "Fixed",
                "hemodynamics": "Oro-facial Muscle Force",
                "summary": "Herbst appliance and Jasper jumper."
            },
            {
                "name": "Passive",
                "badge": "Retention",
                "hemodynamics": "Holds Moved Teeth",
                "summary": "Bonded and banded retainers (fixed); Hawley's retainer (removable)."
            }
        ]
    },
    "appl_ch25_action_components_clasps": {
        "title": "Clasp Explorer (OAS p297-304)",
        "types": [
            {
                "name": "Circumferential",
                "badge": "C Clasp",
                "hemodynamics": "Bucco-cervical Undercut",
                "summary": "Simple; not for partially erupted teeth."
            },
            {
                "name": "Jackson's",
                "badge": "1906",
                "hemodynamics": "Cervical and Both Proximal",
                "summary": "Full or U clasp; two retentive arms."
            },
            {
                "name": "Adams",
                "badge": "0.7 mm",
                "hemodynamics": "Two Arrowheads | Bridge",
                "summary": "Maximum retention; bridge 45 degrees to the long axis."
            },
            {
                "name": "Southend",
                "badge": "Anterior",
                "hemodynamics": "Both Central Incisors",
                "summary": "Retention in the anterior region."
            },
            {
                "name": "Schwarz",
                "badge": "Arrowhead",
                "hemodynamics": "Predecessor of Adams",
                "summary": "Needs special pliers; may injure interdental tissues."
            },
            {
                "name": "Crozat",
                "badge": "Soldered Wire",
                "hemodynamics": "Full Clasp Plus Proximal",
                "summary": "Better retention than the full clasp."
            }
        ]
    },
    "appl_ch25_labial_bows": {
        "title": "Labial Bow Explorer (OAS p304-307)",
        "types": [
            {
                "name": "Short",
                "badge": "0.7 mm",
                "hemodynamics": "Activate 1 mm",
                "summary": "Stiff; minor overjet and anterior space closure."
            },
            {
                "name": "Long",
                "badge": "Premolar to Premolar",
                "hemodynamics": "Canine Guidance",
                "summary": "Also closes space distal to the canine."
            },
            {
                "name": "Split",
                "badge": "1-2 mm",
                "hemodynamics": "Two Buccal Arms",
                "summary": "Anterior retraction; modified form closes a diastema."
            },
            {
                "name": "Reverse",
                "badge": "Two Steps",
                "hemodynamics": "Open Loop | Compensatory Bend",
                "summary": "Loops distal to the canine."
            },
            {
                "name": "Robert's",
                "badge": "0.5 mm",
                "hemodynamics": "Coil 3 mm | Tubing",
                "summary": "Severe proclination, overjet over 4 mm."
            },
            {
                "name": "Mills",
                "badge": "Large Overjet",
                "hemodynamics": "Extensive Looping",
                "summary": "Difficult to make; poor acceptance."
            },
            {
                "name": "High With Apron",
                "badge": "0.4 mm Spring",
                "hemodynamics": "Activate Up to 3 mm",
                "summary": "Large overjet; adults; risk of soft tissue injury."
            },
            {
                "name": "Fitted",
                "badge": "Retainer",
                "hemodynamics": "No Active Movement",
                "summary": "After fixed orthodontic therapy."
            }
        ]
    },
    "appl_ch25_springs_canine_retractors": {
        "title": "Spring and Retractor Explorer (OAS p308-312)",
        "types": [
            {
                "name": "Finger",
                "badge": "0.5 or 0.6 mm",
                "hemodynamics": "Mesio-distal",
                "summary": "Active arm 12-15 mm, helix 3 mm, retentive arm 4-5 mm."
            },
            {
                "name": "Z",
                "badge": "0.5 mm",
                "hemodynamics": "Labial | Minor Rotation",
                "summary": "Open both helices 2-3 mm; one for rotation."
            },
            {
                "name": "T",
                "badge": "0.5 mm",
                "hemodynamics": "Buccal",
                "summary": "Premolars and sometimes canines."
            },
            {
                "name": "Coffin",
                "badge": "1.2 mm",
                "hemodynamics": "Slow Expansion",
                "summary": "Omega wire; pull apart 1-2 mm."
            },
            {
                "name": "U Loop Retractor",
                "badge": "0.6 or 0.7 mm",
                "hemodynamics": "1-2 mm Retraction",
                "summary": "Mechanically least effective."
            },
            {
                "name": "Helical Retractor",
                "badge": "0.6 mm",
                "hemodynamics": "Shallow Sulcus",
                "summary": "Coil 3 mm; open the helix 1 mm."
            },
            {
                "name": "Palatal Retractor",
                "badge": "0.6 mm",
                "hemodynamics": "Palatal Canine",
                "summary": "Coil 3 mm with guide arm; open 2 mm."
            },
            {
                "name": "Buccal Retractor",
                "badge": "0.5 or 0.7 mm",
                "hemodynamics": "Buccal or High Canine",
                "summary": "Supported 0.5 mm in tubing; self supported 0.7 mm."
            }
        ]
    },
    "appl_ch25_screws_baseplate_management": {
        "title": "Base Plate and Care Explorer (OAS p312-318)",
        "types": [
            {
                "name": "Screw",
                "badge": "Patient Activated",
                "hemodynamics": "Key | Split Plate",
                "summary": "Expansion, labial or distal movement."
            },
            {
                "name": "Base Plate",
                "badge": "1.5 - 2 mm",
                "hemodynamics": "Till Distal of First Molar",
                "summary": "Unites all components."
            },
            {
                "name": "Anterior Bite Plane",
                "badge": "Deep Bite",
                "hemodynamics": "Posterior Teeth Erupt",
                "summary": "Plate thickened behind maxillary anteriors."
            },
            {
                "name": "Posterior Bite Plane",
                "badge": "Crossbite",
                "hemodynamics": "Interference Removed",
                "summary": "Plate extended over occlusal surfaces."
            },
            {
                "name": "Wear",
                "badge": "24 Hours",
                "hemodynamics": "Meals Included",
                "summary": "Clean after every meal and before sleep."
            }
        ]
    },
    "appl_ch26_movements_banding_bonding": {
        "title": "Movement and Attachment Explorer (OAS p319-327)",
        "types": [
            {
                "name": "Tipping",
                "badge": "Simplest",
                "hemodynamics": "Single Force on Crown",
                "summary": "Apex moves in the opposite direction."
            },
            {
                "name": "Bodily",
                "badge": "Crown = Root",
                "hemodynamics": "Same Direction",
                "summary": "Equal movement of crown and root."
            },
            {
                "name": "Torquing",
                "badge": "Root",
                "hemodynamics": "Labial or Lingual",
                "summary": "Root movement labio-lingually."
            },
            {
                "name": "Uprighting",
                "badge": "Root",
                "hemodynamics": "Mesio-distal",
                "summary": "Finer detailing of the roots."
            },
            {
                "name": "Banding",
                "badge": "24 Hours Separation",
                "hemodynamics": "Cemented Steel Strip",
                "summary": "Posterior teeth, head gear, crowned teeth."
            },
            {
                "name": "Bonding",
                "badge": "1955 Buonocore",
                "hemodynamics": "30-50% Acid | 45-60 s",
                "summary": "Esthetic; etched depth 20-25 microns."
            }
        ]
    },
    "appl_ch26_passive_components": {
        "title": "Bracket and Attachment Explorer (OAS p327-331)",
        "types": [
            {
                "name": "Edgewise Bracket",
                "badge": "Horizontal Slot",
                "hemodynamics": "Rectangular Wire",
                "summary": "Does not permit tipping; ligated."
            },
            {
                "name": "Ribbon Arch Bracket",
                "badge": "Vertical Slot",
                "hemodynamics": "Round Wire",
                "summary": "Begg appliance; lock pins."
            },
            {
                "name": "Metallic",
                "badge": "Least Friction",
                "hemodynamics": "Can Corrode",
                "summary": "Recycled and sterilized; not esthetic."
            },
            {
                "name": "Ceramic",
                "badge": "Late 1980's",
                "hemodynamics": "Aluminum or Zirconium Oxide",
                "summary": "Brittle, bulky, more friction."
            },
            {
                "name": "Plastic",
                "badge": "Polycarbonate",
                "hemodynamics": "Very High Friction",
                "summary": "Discolors; slot distorts."
            },
            {
                "name": "Buccal Tube",
                "badge": "Molars",
                "hemodynamics": "Single | Double | Triple",
                "summary": "Extra tubes for wires and face bow."
            }
        ]
    },
    "appl_ch26_active_components": {
        "title": "Arch Wire and Elastic Explorer (OAS p331-338)",
        "types": [
            {
                "name": "Stainless Steel",
                "badge": "18/8",
                "hemodynamics": "Adequate All-round",
                "summary": "Biocompatible and economical."
            },
            {
                "name": "Nitinol",
                "badge": "1971",
                "hemodynamics": "Superelastic | Shape Memory",
                "summary": "No bends, loops, solder or weld."
            },
            {
                "name": "Beta Titanium",
                "badge": "T.M.A.",
                "hemodynamics": "Formable | Weldable",
                "summary": "Goldberg and Burstone."
            },
            {
                "name": "Optiflex",
                "badge": "1992",
                "hemodynamics": "Clear Optical Fiber",
                "summary": "Esthetic; no sharp bends."
            },
            {
                "name": "Class II Elastic",
                "badge": "Lower 6 to Upper Front",
                "hemodynamics": "Intermaxillary",
                "summary": "Reduces upper proclination."
            },
            {
                "name": "Class III Elastic",
                "badge": "Upper 6 to Lower Front",
                "hemodynamics": "Intermaxillary",
                "summary": "Retracts lower anteriors."
            },
            {
                "name": "Box Elastic",
                "badge": "Open Bite",
                "hemodynamics": "Forced Eruption",
                "summary": "Upper and lower anteriors."
            }
        ]
    },
    "appl_ch26_techniques_stages": {
        "title": "Technique Explorer (OAS p338-346)",
        "types": [
            {
                "name": "Pin and Tube",
                "badge": "1912",
                "hemodynamics": "Vertical Tube | Soldered Pins",
                "summary": "Angle."
            },
            {
                "name": "Ribbon Arch",
                "badge": "1925",
                "hemodynamics": "First True Bracket",
                "summary": "Angle; gold wires and lock pins."
            },
            {
                "name": "Edgewise",
                "badge": "1928",
                "hemodynamics": "0.022 x 0.028 inch",
                "summary": "Control in all three planes; heavy forces."
            },
            {
                "name": "Begg",
                "badge": "Three Stages",
                "hemodynamics": "Light Differential Force",
                "summary": "Tipping, then uprighting and torquing."
            },
            {
                "name": "Straight Wire",
                "badge": "1970's",
                "hemodynamics": "Programmed Bracket",
                "summary": "Andrews; little wire bending."
            },
            {
                "name": "Lingual",
                "badge": "1976",
                "hemodynamics": "Craven Kurz",
                "summary": "Esthetic; poor access, speech, hygiene."
            }
        ]
    },
    "appl_ch27_functional_general_principles": {
        "title": "Functional Appliance Classification (OAS p348)",
        "types": [
            {
                "name": "Tooth Borne Active",
                "badge": "Basis I",
                "hemodynamics": "Screws or Springs",
                "summary": "Modified activator and bionator with intrinsic force for transverse or antero-posterior change."
            },
            {
                "name": "Tooth Borne Passive",
                "badge": "Basis I",
                "hemodynamics": "No Intrinsic Force",
                "summary": "Activator, bionator, Herbst; depend on soft tissue stretch and muscular activity."
            },
            {
                "name": "Tissue Borne Passive",
                "badge": "Basis I",
                "hemodynamics": "Vestibular",
                "summary": "Functional Regulator of Frankel; little or no contact with the dentition."
            },
            {
                "name": "Myotonic / Myodynamic",
                "badge": "Basis II",
                "hemodynamics": "Muscle Mass | Muscle Activity",
                "summary": "Myotonic depend on muscle mass; myodynamic on muscle activity."
            },
            {
                "name": "Group I",
                "badge": "Basis IV",
                "hemodynamics": "Force Direct to Teeth",
                "summary": "Oral screen and inclined planes."
            },
            {
                "name": "Group II",
                "badge": "Basis IV",
                "hemodynamics": "Repositions Mandible",
                "summary": "Activator and bionator."
            },
            {
                "name": "Group III",
                "badge": "Basis IV",
                "hemodynamics": "Works in the Vestibule",
                "summary": "Frankel appliance and vestibular screen."
            }
        ]
    },
    "appl_ch27_vestibular_screen_lip_bumper": {
        "title": "Screen and Bumper Explorer (OAS p353-356)",
        "types": [
            {
                "name": "Vestibular Screen",
                "badge": "Newell 1912",
                "hemodynamics": "Apply or Eliminate Force",
                "summary": "Acrylic shield in the labial vestibule, for mouth breathing and other habits."
            },
            {
                "name": "Hotz Modification",
                "badge": "Metal Ring",
                "hemodynamics": "Lip Exercises",
                "summary": "Ring projects between the lips."
            },
            {
                "name": "Lingual Screen",
                "badge": "Tongue Thrust",
                "hemodynamics": "Joined Through the Bite",
                "summary": "Thick wire in the lateral incisor region."
            },
            {
                "name": "Screen With Holes",
                "badge": "Mouth Breather",
                "hemodynamics": "Closed in Phases",
                "summary": "Holes are gradually closed."
            },
            {
                "name": "Lip Bumper",
                "badge": "Removable-Fixed",
                "hemodynamics": "0.9 mm Wire",
                "summary": "Shields the lower lip; augments anchorage."
            },
            {
                "name": "Denholtz Appliance",
                "badge": "Maxillary",
                "hemodynamics": "Upper Lip Bumper",
                "summary": "Similar design in the upper arch."
            }
        ]
    },
    "appl_ch27_activator": {
        "title": "Construction Bite Explorer (OAS p357-359)",
        "types": [
            {
                "name": "Usual Bite",
                "badge": "Most Cases",
                "hemodynamics": "4-5 mm Forward",
                "summary": "Opened 2-3 mm beyond the freeway space."
            },
            {
                "name": "Low Bite: H Activator",
                "badge": "Horizontal Grower",
                "hemodynamics": "Marked Forward | Minimal Opening",
                "summary": "Class II, division 1; opening within the inter-occlusal clearance."
            },
            {
                "name": "High Bite: V Activator",
                "badge": "Vertical Grower",
                "hemodynamics": "3-5 mm Forward | 4-6 mm Open",
                "summary": "Class II, division 1; or a maximum of 4 mm beyond the resting position."
            },
            {
                "name": "No Forward Positioning",
                "badge": "Vertical Problems",
                "hemodynamics": "Deep Bite | Open Bite",
                "summary": "Bite taken without advancing the mandible."
            },
            {
                "name": "Posterior Positioning",
                "badge": "Class III",
                "hemodynamics": "2 mm Back | 5 mm Open",
                "summary": "Mandible retruded and opened enough to clear the bite."
            }
        ]
    },
    "appl_ch27_activator_modifications": {
        "title": "Activator Modification Explorer (OAS p362-366)",
        "types": [
            {
                "name": "Schwarz",
                "badge": "Bow Activator",
                "hemodynamics": "Elastic Bow",
                "summary": "Step wise advancement and transverse mobility."
            },
            {
                "name": "Wunderer",
                "badge": "Class III",
                "hemodynamics": "Anterior Screw",
                "summary": "Maxillary portion forwards, mandibular portion backwards."
            },
            {
                "name": "Schmuth",
                "badge": "Cybernator",
                "hemodynamics": "Omega Palatal Wire",
                "summary": "Anterior maxillary acrylic reduced."
            },
            {
                "name": "Propulsor",
                "badge": "Muhlemann, Hotz",
                "hemodynamics": "No Wire",
                "summary": "Hybrid of monobloc and oral screen."
            },
            {
                "name": "Palate Free",
                "badge": "Metzelder",
                "hemodynamics": "Longer Wear",
                "summary": "Useful in TMJ dysfunction."
            },
            {
                "name": "Karwetzky",
                "badge": "U Bow",
                "hemodynamics": "Types I, II, III",
                "summary": "Class II division 1, Class III, asymmetry."
            },
            {
                "name": "Herren",
                "badge": "Over-compensated",
                "hemodynamics": "100 gm per mm",
                "summary": "Clasped to the maxillary arch."
            }
        ]
    },
    "appl_ch27_function_regulator_frankel": {
        "title": "Function Regulator Types (OAS p367-372)",
        "types": [
            {
                "name": "FR 1a",
                "badge": "Class I",
                "hemodynamics": "Minor to Moderate Crowding",
                "summary": "Also Class I deep bite; lingual bow, no lingual pad."
            },
            {
                "name": "FR 1b",
                "badge": "Class II div 1",
                "hemodynamics": "Overjet up to 5 mm",
                "summary": "Lingual acrylic pad and springs."
            },
            {
                "name": "FR 1c",
                "badge": "Class II div 1",
                "hemodynamics": "Overjet over 7 mm",
                "summary": "Split buccal shields; multiple stage advancement."
            },
            {
                "name": "FR 2",
                "badge": "Class II",
                "hemodynamics": "Divisions 1 and 2",
                "summary": "Most commonly used."
            },
            {
                "name": "FR 3",
                "badge": "Class III",
                "hemodynamics": "Maxillary Retrusion",
                "summary": "Lip pads in the upper vestibule; labial bow in the lower arch."
            },
            {
                "name": "FR 4",
                "badge": "Open Bite",
                "hemodynamics": "Bimaxillary Protrusion",
                "summary": "No canine loops or protrusion bow; 4 occlusal rests."
            },
            {
                "name": "FR 5",
                "badge": "Long Face",
                "hemodynamics": "With Head Gear",
                "summary": "Posterior bite blocks and head gear tubes."
            }
        ]
    },
    "appl_ch27_bionator_twin_block": {
        "title": "Bionator and Twin Block Explorer (OAS p373-376)",
        "types": [
            {
                "name": "Standard Bionator",
                "badge": "Class II div 1, Class I",
                "hemodynamics": "Narrow Arches",
                "summary": "Slender acrylic body; anterior maxilla uncovered."
            },
            {
                "name": "Class III Bionator",
                "badge": "Reverse",
                "hemodynamics": "Palatal Arch Reversed",
                "summary": "Vestibular wire over the lower incisors."
            },
            {
                "name": "Open Bite Bionator",
                "badge": "Tongue Control",
                "hemodynamics": "Anterior Acrylic",
                "summary": "Stops the tongue thrusting between the teeth."
            },
            {
                "name": "Twin Block",
                "badge": "45 Degrees",
                "hemodynamics": "5-7 mm Forward",
                "summary": "Upper and lower plates with inclined bite blocks."
            },
            {
                "name": "Fixed Twin Block",
                "badge": "Bonded",
                "hemodynamics": "Resembles Herbst",
                "summary": "Inclined planes instead of telescopic tubes."
            }
        ]
    },
    "appl_ch27_herbst_jasper_jumper": {
        "title": "Fixed Functional Explorer (OAS p376-380)",
        "types": [
            {
                "name": "Banded Herbst",
                "badge": "First Premolars and Molars",
                "hemodynamics": "Pivots on Bands",
                "summary": "Tube on the upper first molar, rod on the lower first premolar."
            },
            {
                "name": "Bonded Herbst",
                "badge": "Acrylic Splint",
                "hemodynamics": "Wire Reinforced",
                "summary": "Covers all teeth except the anteriors."
            },
            {
                "name": "Jasper Jumper",
                "badge": "1980",
                "hemodynamics": "Flexible Module",
                "summary": "Steel coil with polyurethane cover; seven sizes, 26-38 mm."
            }
        ]
    },
    "appl_ch28_orthopaedic_force_head_gear": {
        "title": "Head Gear Assembly Explorer (OAS p384)",
        "types": [
            {
                "name": "Outer Bow",
                "badge": "1.5 mm",
                "hemodynamics": "Short | Medium | Long",
                "summary": "Contoured around the face; hook takes the force element."
            },
            {
                "name": "Inner Bow",
                "badge": "1.25 mm",
                "hemodynamics": "Buccal Tubes of Upper 6",
                "summary": "Stops mesial to the tubes."
            },
            {
                "name": "Junction",
                "badge": "Midline",
                "hemodynamics": "Soldered or Welded",
                "summary": "Shifted from the midline for asymmetric force."
            },
            {
                "name": "Force Element",
                "badge": "Active Part",
                "hemodynamics": "Springs | Elastics",
                "summary": "Connects the face bow to the head cap or neck strap."
            },
            {
                "name": "Head Cap or Cervical Strap",
                "badge": "Anchorage",
                "hemodynamics": "Skull | Neck",
                "summary": "Chosen according to the patient's needs."
            }
        ]
    },
    "appl_ch28_head_gear_types_uses": {
        "title": "Head Gear Type Explorer (OAS p386-387)",
        "types": [
            {
                "name": "Cervical",
                "badge": "Nape of Neck",
                "hemodynamics": "Inferior and Distal",
                "summary": "Extrudes upper molars; low mandibular angle cases."
            },
            {
                "name": "Occipital",
                "badge": "Back of Head",
                "hemodynamics": "Superior and Distal",
                "summary": "Distal and superior force on the maxilla and teeth."
            },
            {
                "name": "Combination",
                "badge": "Both",
                "hemodynamics": "Distal, Slightly Upward",
                "summary": "Resultant altered by the proportion of the two forces."
            }
        ]
    },
    "appl_ch28_face_mask": {
        "title": "Face Mask Explorer (OAS p392-393)",
        "types": [
            {
                "name": "Hickham",
                "badge": "Chin and Top of Head",
                "hemodynamics": "15% Head | 85% Chin",
                "summary": "Long arms end behind the ears; unilateral force possible."
            },
            {
                "name": "Delaire",
                "badge": "Chin and Forehead",
                "hemodynamics": "Squarish Frame",
                "summary": "Wire in front of the mouth for elastics."
            },
            {
                "name": "Tubinger",
                "badge": "Modified Delaire",
                "hemodynamics": "Two Midline Rods",
                "summary": "Forehead cap and cross bar slide along the rods."
            },
            {
                "name": "Petit",
                "badge": "Modified Delaire",
                "hemodynamics": "Single Midline Rod",
                "summary": "Forehead cap, chin cup and cross bar adjustable."
            }
        ]
    },
    "appl_ch28_chin_cup": {
        "title": "Chin Cup Explorer (OAS p393-394)",
        "types": [
            {
                "name": "Occipital Pull",
                "badge": "Commonest",
                "hemodynamics": "Occipital Anchorage",
                "summary": "Class III with mild to moderate mandibular prognathism."
            },
            {
                "name": "Vertical Pull",
                "badge": "Long Face",
                "hemodynamics": "Parietal Anchorage",
                "summary": "Steep mandibular plane angle, excessive anterior facial height."
            }
        ]
    },
    "corr_ch29_goals_incisor_relationship": {
        "title": "Final Interincisal Relation Explorer (OAS p396-398)",
        "types": [
            {
                "name": "Class I",
                "badge": "Maintain",
                "hemodynamics": "Relation Satisfactory",
                "summary": "Make provision in the plan to preserve the existing relation."
            },
            {
                "name": "Class II Division 1",
                "badge": "By Skeletal Severity",
                "hemodynamics": "Retrocline | Bodily | Growth or Surgery",
                "summary": "Class I base: retroclination. Mild Class II: retroclination or bodily lingual movement, often with extraction. Severe: growth modification or surgery."
            },
            {
                "name": "Class II Division 2",
                "badge": "Torque or Procline",
                "hemodynamics": "Palatal Root Torque",
                "summary": "Class I or mild Class II base: palatal root torque. Severe: procline to a division 1 pattern, then growth modification or surgery."
            },
            {
                "name": "Class III",
                "badge": "Postural or Severe",
                "hemodynamics": "Procline Upper | Retrocline Lower",
                "summary": "Postural: procline the upper incisors. Severe: also retrocline the lower incisors. Very severe: surgery may be considered."
            }
        ]
    },
    "corr_ch29_space_extraction_anchorage_retention": {
        "title": "Extraction Planning Explorer (OAS p399-401)",
        "types": [
            {
                "name": "Class I: Both Arches",
                "badge": "Molar Class I",
                "hemodynamics": "Canine Class I",
                "summary": "Extraction in both arches maintains the buccal occlusal relationship."
            },
            {
                "name": "Class II: Upper Only",
                "badge": "Molar Class II",
                "hemodynamics": "Canine Class I",
                "summary": "Reduces upper proclination and discourages forward development of the upper arch."
            },
            {
                "name": "Class II: Both Arches",
                "badge": "Molar Class I",
                "hemodynamics": "Canine Class I",
                "summary": "Used with lower crowding or when molars are not in full Class II occlusion."
            },
            {
                "name": "Class III: Lower Only",
                "badge": "Molar Class III",
                "hemodynamics": "Canine Class I",
                "summary": "Upper extraction is avoided because it may retard forward development of the maxilla."
            },
            {
                "name": "Class III: Both Arches",
                "badge": "Molar Class I",
                "hemodynamics": "Canine Class I",
                "summary": "Alternative plan with a Class I molar and canine relation at the end."
            }
        ]
    },
    "corr_ch30_midline_diastema": {
        "title": "Midline Diastema Cause Explorer (OAS p403-406)",
        "types": [
            {
                "name": "Transient",
                "badge": "Self-correcting",
                "hemodynamics": "Deciduous Spacing | Ugly Duckling Stage",
                "summary": "Erupting canines push the lateral incisor roots mesially; the space closes when the canines erupt."
            },
            {
                "name": "Tooth Material - Arch Length",
                "badge": "Excess Arch",
                "hemodynamics": "Missing Teeth | Microdontia | Macrognathia",
                "summary": "Arch length exceeds tooth material; also extraction with drifting of adjacent teeth. Shown by model analysis."
            },
            {
                "name": "Thick Labial Frenum",
                "badge": "Blanch Test Positive",
                "hemodynamics": "Notched Interdental Bone",
                "summary": "Fibrous tissue between the centrals prevents approximation. Frenectomy."
            },
            {
                "name": "Pressure Habits",
                "badge": "Habit Breaker",
                "hemodynamics": "Thumb Sucking | Tongue Thrusting",
                "summary": "Usually with proclination and generalized anterior spacing."
            },
            {
                "name": "Midline Pathology",
                "badge": "Radiograph",
                "hemodynamics": "Cyst | Tumor | Odontome | Mesiodens",
                "summary": "Treat the pathology; extract an unerupted mesiodens."
            },
            {
                "name": "Iatrogenic and Racial",
                "badge": "RME Sign",
                "hemodynamics": "Intermaxillary Suture Opening | Negroid Race",
                "summary": "Diastema during rapid maxillary expansion shows opening of the intermaxillary suture. Racial and familial tendency exists."
            }
        ]
    },
    "corr_ch30_spacing_crowding_rotations": {
        "title": "Spacing, Crowding and Rotation Explorer (OAS p409-414)",
        "types": [
            {
                "name": "Spacing",
                "badge": "Excess Arch Length",
                "hemodynamics": "Elastic Chain | Crown | Prosthesis",
                "summary": "Remove the cause; labial bow with proclination; fixed appliance for generalized spacing; crown or prosthesis for small or missing laterals."
            },
            {
                "name": "Crowding",
                "badge": "Deficient Arch Length",
                "hemodynamics": "1 mm per mm of Crowding",
                "summary": "Gain space first, then align with removable springs or fixed multilooped or nickel-titanium wires."
            },
            {
                "name": "Anterior Rotation",
                "badge": "Needs Space",
                "hemodynamics": "Z Spring if Mild",
                "summary": "Rotated anteriors occupy less space, so derotation needs additional space."
            },
            {
                "name": "Posterior Rotation",
                "badge": "Gives Space",
                "hemodynamics": "Couple | Elastic Thread",
                "summary": "Rotated posteriors occupy more space, so derotation gains space."
            }
        ]
    },
    "corr_ch31_class_ii_division_1": {
        "title": "Class II Treatment Explorer (OAS p418-423)",
        "types": [
            {
                "name": "Growing: Maxillary Prognathism",
                "badge": "Headgear",
                "hemodynamics": "Restrict Maxillary Growth",
                "summary": "Face bow with headgear."
            },
            {
                "name": "Growing: Mandibular Retrognathism",
                "badge": "Myofunctional",
                "hemodynamics": "Activator | Functional Regulator",
                "summary": "At the end of growth: Herbst appliance or Jasper Jumper."
            },
            {
                "name": "Growing: Both",
                "badge": "Combined",
                "hemodynamics": "Activator With Headgear",
                "summary": "Restricts maxillary and promotes mandibular growth."
            },
            {
                "name": "Not Growing: Mild to Moderate",
                "badge": "Camouflage",
                "hemodynamics": "Extraction of Some Teeth",
                "summary": "Usually first premolars; the skeletal discrepancy itself is not addressed."
            },
            {
                "name": "Not Growing: Severe",
                "badge": "Surgery",
                "hemodynamics": "Maxillary Set Back | Mandibular Advancement",
                "summary": "Undertaken after the completion of growth."
            },
            {
                "name": "Dental Class II",
                "badge": "Any Age",
                "hemodynamics": "Orthodontic Treatment as Needed",
                "summary": "No skeletal discrepancy."
            }
        ]
    },
    "corr_ch31_class_ii_division_2": {
        "title": "Class II Division 2 Explorer (OAS p423-424)",
        "types": [
            {
                "name": "Classical Type",
                "badge": "Laterals Overlap",
                "hemodynamics": "Retroclined Centrals",
                "summary": "Retroclined upper centrals overlapped by the lateral incisors."
            },
            {
                "name": "Variations",
                "badge": "Less Common",
                "hemodynamics": "Laterals | Very Rarely Canines",
                "summary": "Retroclined laterals, and very rarely canines, along with the centrals."
            },
            {
                "name": "Severe Form",
                "badge": "Gingival Trauma",
                "hemodynamics": "Very Deep Bite",
                "summary": "Periodontal trauma on the upper palatal and lower labial aspects."
            },
            {
                "name": "Mixed Dentition Plan",
                "badge": "Convert to Division 1",
                "hemodynamics": "Procline, Then Functional Appliance",
                "summary": "The maxillary incisors are proclined first and a functional appliance follows."
            }
        ]
    },
    "corr_ch32_class_iii_malocclusion": {
        "title": "Class III Treatment Explorer (OAS p428-432)",
        "types": [
            {
                "name": "Growing: Maxillary Retrognathism",
                "badge": "Face Mask",
                "hemodynamics": "Protract Maxilla",
                "summary": "Frankel III can intercept maxillary skeletal retrusion; severe cases need reverse head gear or a face mask."
            },
            {
                "name": "Growing: Mandibular Prognathism",
                "badge": "Chin Cup",
                "hemodynamics": "With High Pull Head Gear",
                "summary": "Intercepts Class III due to mandibular prognathism."
            },
            {
                "name": "Growing: Both",
                "badge": "Combined",
                "hemodynamics": "Face Mask, Then Chin Cap or Myofunctional",
                "summary": "Face mask followed by chin cap or myofunctional appliances for Class III."
            },
            {
                "name": "Not Growing: Mild to Moderate",
                "badge": "Camouflage",
                "hemodynamics": "Extraction of Some Teeth",
                "summary": "Lower first premolars with Class III elastics when the lower arch is deficient."
            },
            {
                "name": "Not Growing: Severe",
                "badge": "Surgery",
                "hemodynamics": "Le Fort I | Mandibular Set Back",
                "summary": "Maxillary advancement for deficiency; mandibular set back for prognathism."
            },
            {
                "name": "Pseudo Class III",
                "badge": "Remove Cause",
                "hemodynamics": "Occlusal Prematurity | Forward Closure",
                "summary": "Improves on removal of the cause."
            }
        ]
    },
    "corr_ch33_open_bite": {
        "title": "Open Bite Explorer (OAS p433-440)",
        "types": [
            {
                "name": "Skeletal Anterior",
                "badge": "Long Face",
                "hemodynamics": "Steep Mandibular Plane | Lower Height Increased",
                "summary": "FR IV or modified activator with bite blocks during growth; vertical pull head gear with chin cup; surgery in adults."
            },
            {
                "name": "Dental Anterior",
                "badge": "Habit Related",
                "hemodynamics": "Proclined Upper Anteriors | Narrow Maxilla",
                "summary": "Habit breaker, then fixed appliance with box elastics in mild to moderate cases."
            },
            {
                "name": "Posterior: Mechanical Interference",
                "badge": "Submerged Tooth",
                "hemodynamics": "Ankylosis | Supernumerary | Tongue",
                "summary": "Remove the cause, lateral tongue spikes, extrusion; crowns on ankylosed teeth."
            },
            {
                "name": "Posterior: Eruption Failure",
                "badge": "Poor Response",
                "hemodynamics": "No Other Disorder",
                "summary": "Disturbance of the eruption mechanism itself; may not respond to orthodontic treatment."
            }
        ]
    },
    "corr_ch34_crossbite_classification_etiology": {
        "title": "Crossbite Type Explorer (OAS p441-443)",
        "types": [
            {
                "name": "Skeletal",
                "badge": "Jaw Size",
                "hemodynamics": "Inherited | Embryological Defect",
                "summary": "Anterior: retarded or backwardly placed maxilla, or excessive mandibular growth. Posterior: narrow upper arch."
            },
            {
                "name": "Dental",
                "badge": "Localized",
                "hemodynamics": "Eruption Path | Trauma | Supernumerary",
                "summary": "One or more teeth abnormally related to the opposing arch; crowding may displace upper teeth lingually."
            },
            {
                "name": "Functional",
                "badge": "Mandibular Deviation",
                "hemodynamics": "Occlusal Interference | Muscular Reflex",
                "summary": "Unilateral posterior crossbite, or anterior crossbite in pseudo Class III."
            },
            {
                "name": "Buccal Non-occlusion",
                "badge": "Scissors Bite",
                "hemodynamics": "Upper Posteriors Buccal",
                "summary": "Maxillary posteriors occlude entirely on the buccal aspect of the mandibular posteriors."
            },
            {
                "name": "Lingual Non-occlusion",
                "badge": "Posterior",
                "hemodynamics": "Upper Posteriors Lingual",
                "summary": "Maxillary posteriors occlude entirely on the lingual aspect of the mandibular posteriors."
            }
        ]
    },
    "corr_ch34_crossbite_management": {
        "title": "Crossbite Appliance Explorer (OAS p446-448)",
        "types": [
            {
                "name": "Tongue Blade",
                "badge": "Developing, Single Tooth",
                "hemodynamics": "1-2 Hours | About 2 Weeks",
                "summary": "Rests on the lower tooth as a fulcrum and presses the palatal aspect of the upper tooth."
            },
            {
                "name": "Catlan's Appliance",
                "badge": "45 Degrees",
                "hemodynamics": "Acrylic or Cast Metal | Up to 6 Weeks",
                "summary": "Lower inclined plane for palatally displaced maxillary incisors with adequate space."
            },
            {
                "name": "Z Spring",
                "badge": "One or Two Teeth",
                "hemodynamics": "Posterior Bite Plane in Deep Bite",
                "summary": "Double cantilever spring; needs adequate space for labialization."
            },
            {
                "name": "Crossbite Elastics",
                "badge": "Single Molar",
                "hemodynamics": "Upper Palatal to Lower Buccal | Six Weeks",
                "summary": "Worn day and night; can extrude the teeth."
            },
            {
                "name": "Coffin Spring and Quad Helix",
                "badge": "Dento-alveolar",
                "hemodynamics": "1.25 mm Omega | Four Helices",
                "summary": "Skeletal changes are possible in young patients."
            },
            {
                "name": "Rapid Maxillary Expansion",
                "badge": "Bilateral Skeletal",
                "hemodynamics": "Mid-palatal Suture",
                "summary": "For a deep palate, nasal obstruction and narrow maxilla."
            }
        ]
    },
    "corr_ch35_deep_bite": {
        "title": "Deep Bite Explorer (OAS p451-456)",
        "types": [
            {
                "name": "Skeletal",
                "badge": "Horizontal Grower",
                "hemodynamics": "Parallel Planes | Reduced Facial Height",
                "summary": "Upward and forward rotation of the mandible; reduced freeway space. Molar extrusion increases the anterior facial height."
            },
            {
                "name": "Dental: Anterior Over-eruption",
                "badge": "Normal Clearance",
                "hemodynamics": "Excessive Curve of Spee | Class II",
                "summary": "Lower incisors erupt to the palatal mucosa. Normal clearance indicates intrusion of the incisors."
            },
            {
                "name": "Dental: Molar Infra-occlusion",
                "badge": "Large Clearance",
                "hemodynamics": "Lateral Tongue Thrust | Early Tooth Loss",
                "summary": "Partially erupted molars. Extrude with a trimmed activator, bionator or bite plane."
            },
            {
                "name": "Incomplete Overbite",
                "badge": "No Contact",
                "hemodynamics": "Lower Incisors Free",
                "summary": "Lower incisors touch neither the upper incisors nor the palate."
            },
            {
                "name": "Complete Overbite",
                "badge": "Palatal Trauma",
                "hemodynamics": "Lower Incisors in Contact",
                "summary": "Lower incisors touch the palatal surface of the upper incisors or the palatal tissue."
            }
        ]
    },
    "corr_ch36_cleft_embryology_classification": {
        "title": "Cleft Classification Explorer (OAS p459-461)",
        "types": [
            {
                "name": "Davis and Ritchie (1922)",
                "badge": "3 Groups",
                "hemodynamics": "Pre Alveolar | Post Alveolar | Alveolar",
                "summary": "Based on the location of the cleft relative to the alveolar process."
            },
            {
                "name": "Veau (1931)",
                "badge": "4 Groups",
                "hemodynamics": "Soft | Hard and Soft | Unilateral | Bilateral",
                "summary": "Groups 3 and 4 are complete clefts of palate, lip and alveolar ridge."
            },
            {
                "name": "Fogh Andersen (1942)",
                "badge": "3 Groups",
                "hemodynamics": "Lip | Lip and Palate | Palate",
                "summary": "Groups 1 and 2 are single or double."
            },
            {
                "name": "Schuchardt and Pfeifer",
                "badge": "Symbolic",
                "hemodynamics": "Rectangles and Triangle",
                "summary": "Simple, but difficult to write, type and communicate."
            },
            {
                "name": "Kernahan's Stripped Y",
                "badge": "Symbolic",
                "hemodynamics": "Nine Blocks",
                "summary": "1, 4 lip; 2, 5 alveolus; 3, 6 hard palate anterior and 7, 8 posterior to the incisive foramen; 9 soft palate."
            },
            {
                "name": "LAHSHAL (1987)",
                "badge": "Letters",
                "hemodynamics": "Right to Left",
                "summary": "Lip, alveolus, hard palate, soft palate, hard palate, alveolus, lip."
            }
        ]
    },
    "corr_ch36_cleft_management": {
        "title": "Cleft Management Stage Explorer (OAS p463-466)",
        "types": [
            {
                "name": "Stage One",
                "badge": "Birth to 18 Months",
                "hemodynamics": "Obturator | Orthopaedics | Surgery",
                "summary": "Passive obturator, presurgical orthopaedics, lip closure and palate closure."
            },
            {
                "name": "Stage Two",
                "badge": "18 Months to 5 Years",
                "hemodynamics": "Primary Dentition",
                "summary": "Adjust the obturator, check eruption, hygiene, restorations; usually no orthodontic treatment."
            },
            {
                "name": "Stage Three",
                "badge": "6 to 11 Years",
                "hemodynamics": "Mixed Dentition",
                "summary": "Anterior crossbite with a Z spring; buccal crossbite with quad helix or screws."
            },
            {
                "name": "Stage Four",
                "badge": "12 to 18 Years",
                "hemodynamics": "Permanent Dentition",
                "summary": "Fixed appliance, face mask for a hypoplastic maxilla, prosthesis, long term retention."
            }
        ]
    },
    "surg_ch37_minor_procedures": {
        "title": "Minor Surgical Procedures Explorer (OAS p467-472)",
        "types": [
            {
                "name": "Extraction",
                "badge": "Commonest",
                "hemodynamics": "Atraumatic | Preserve Bony Plates",
                "summary": "Therapeutic, serial, carious, malformed, supernumerary or impacted teeth. Sutures stay for a week after a flap."
            },
            {
                "name": "Surgical Uncovering",
                "badge": "Impacted Canine",
                "hemodynamics": "Locate | Judge | Expose | Attach",
                "summary": "Remove bone up to the maximum height of contour, then guide the tooth with a ligature wire."
            },
            {
                "name": "Frenectomy",
                "badge": "Midline Diastema",
                "hemodynamics": "Excise to Bone Level",
                "summary": "Remove palatal and inter-maxillary suture fibres; undermine the lip mucosa."
            },
            {
                "name": "Corticotomy",
                "badge": "Hastens Movement",
                "hemodynamics": "Interdental Bony Cuts",
                "summary": "For dental proclination with spacing. Do not totally separate the units."
            },
            {
                "name": "Pericision",
                "badge": "Retention",
                "hemodynamics": "2 mm Apical to Crest",
                "summary": "Cuts trans-septal and alveolar crestal fibres after correction of rotations."
            }
        ]
    },
    "surg_ch37_orthognathic_surgery": {
        "title": "Orthognathic Surgery Explorer (OAS p472-478)",
        "types": [
            {
                "name": "Mandibular Prognathism",
                "badge": "Set Back",
                "hemodynamics": "Sagittal Split | Sub Condylar",
                "summary": "Sagittal split osteotomy with set back, or oblique sub condylar (sub sigmoid) osteotomy."
            },
            {
                "name": "Mandibular Retrognathism",
                "badge": "Advancement",
                "hemodynamics": "Sagittal Split | Genioplasty",
                "summary": "Sagittal split with advancement; a forward sliding genioplasty may be added."
            },
            {
                "name": "Maxillary Hypoplasia",
                "badge": "Le Fort I",
                "hemodynamics": "Advancement",
                "summary": "Le Fort I osteotomy with maxillary advancement."
            },
            {
                "name": "Vertical Maxillary Excess",
                "badge": "Long Face",
                "hemodynamics": "Le Fort I Impaction",
                "summary": "Also used in skeletal open bite with Angle's Class I or II."
            },
            {
                "name": "Bimaxillary Protrusion",
                "badge": "Segmental",
                "hemodynamics": "Upper and Lower Set Back",
                "summary": "Maxillary and mandibular segmental osteotomy to set back the anterior segments."
            },
            {
                "name": "Deep Bite",
                "badge": "Lower Segment",
                "hemodynamics": "Downwards and Forwards",
                "summary": "Lower anterior dento-alveolar segmental osteotomy."
            }
        ]
    },
    "surg_ch38_retention_relapse": {
        "title": "Causes of Relapse Explorer (OAS p479-481)",
        "types": [
            {
                "name": "Stretched Fibres",
                "badge": "4 and 40 Weeks",
                "hemodynamics": "Principal Fast | Gingival Sluggish",
                "summary": "Full-time retention for 4-5 months, then a reduced basis for a further 7-8 months."
            },
            {
                "name": "Continued Growth",
                "badge": "Skeletal Cases",
                "hemodynamics": "Class II | Class III | Open and Deep Bite",
                "summary": "The original pattern resurfaces if treatment ends before growth. Retain until active growth is completed."
            },
            {
                "name": "Bone Adaptation",
                "badge": "Osteoid",
                "hemodynamics": "Lightly Calcified Bone",
                "summary": "Trabeculae lie parallel to the force during treatment and revert to perpendicular during retention."
            },
            {
                "name": "Muscle Imbalance",
                "badge": "Musculature School",
                "hemodynamics": "Harmonize Muscles",
                "summary": "Imbalance at the end of therapy can make the malocclusion reappear."
            },
            {
                "name": "Persistent Etiology",
                "badge": "Theorem 2",
                "hemodynamics": "Thumb Sucking | Tongue Thrust",
                "summary": "Identify the cause at diagnosis and eliminate it."
            },
            {
                "name": "Unstable Occlusion and Third Molars",
                "badge": "18-21 Years",
                "hemodynamics": "Slide Not Over 1.5-2 mm",
                "summary": "Good intercuspation gives stability; erupting third molars are believed to cause late anterior crowding."
            }
        ]
    },
    "surg_ch38_retainers": {
        "title": "Retainer Explorer (OAS p484-488)",
        "types": [
            {
                "name": "Hawley's",
                "badge": "1920",
                "hemodynamics": "Removable | Most Frequently Used",
                "summary": "Molar clasps and a short labial bow from canine to canine with adjustment loops."
            },
            {
                "name": "Begg",
                "badge": "Wrap-Around",
                "hemodynamics": "No Cross-Over Wire",
                "summary": "Labial wire curves around the last erupted molar into the palatal acrylic."
            },
            {
                "name": "Spring Aligner",
                "badge": "Active Retainer",
                "hemodynamics": "Lower Anterior Rotations",
                "summary": "Labial and lingual wire segments in clear acrylic; made on a wax set up when active."
            },
            {
                "name": "Kesling Positioner",
                "badge": "1945",
                "hemodynamics": "Thermoplastic Rubber",
                "summary": "Covers both arches. Speech difficulty and risk of TMJ problems."
            },
            {
                "name": "Bonded Lingual",
                "badge": "Fixed",
                "hemodynamics": "Steel or Blue Elgiloy",
                "summary": "Wire follows the anterior curvature and is bonded on the canines."
            },
            {
                "name": "Band and Spur",
                "badge": "Single Tooth",
                "hemodynamics": "Rotation | Displacement",
                "summary": "Spurs soldered to a band overlap the adjacent teeth."
            }
        ]
    },
    "misc_ch39_soldering_welding": {
        "title": "Joining Metals Explorer (OAS p491-495)",
        "types": [
            {
                "name": "Soldering",
                "badge": "Below 450 C",
                "hemodynamics": "Filler Metal | Capillary Flow",
                "summary": "Filler with a substantially lower fusion temperature; reducing flame, flux and quenching."
            },
            {
                "name": "Brazing",
                "badge": "Above 450 C",
                "hemodynamics": "Same Procedure",
                "summary": "Differs from soldering only in the fusion temperature of the filler."
            },
            {
                "name": "Cold Welding",
                "badge": "Pressure Only",
                "hemodynamics": "Hammering",
                "summary": "Example: gold foil filling."
            },
            {
                "name": "Spot Welding",
                "badge": "Orthodontic",
                "hemodynamics": "Heat and Pressure",
                "summary": "Low voltage, high amperage current through copper electrodes for not more than 1/10th of a second."
            }
        ]
    },
    "misc_ch39_study_models": {
        "title": "Model Trimming Explorer (OAS p499)",
        "types": [
            {
                "name": "Lower Buccal Cut",
                "badge": "60 Degrees",
                "hemodynamics": "5-6 mm From the Teeth",
                "summary": "Angle measured to the back of the model."
            },
            {
                "name": "Lower Anterior",
                "badge": "Curve",
                "hemodynamics": "5-6 mm From the Labial Surface",
                "summary": "Follows the curvature of the lower anterior teeth."
            },
            {
                "name": "Lower Posterior Cut",
                "badge": "115 Degrees",
                "hemodynamics": "13-15 mm Long",
                "summary": "The upper posterior cuts are trimmed flush with it."
            },
            {
                "name": "Upper Buccal Cut",
                "badge": "65 Degrees",
                "hemodynamics": "5 mm From the Teeth",
                "summary": "Measured from the most posterior teeth."
            },
            {
                "name": "Upper Anterior Cut",
                "badge": "30 Degrees",
                "hemodynamics": "Meets at the Midline",
                "summary": "Equal cuts from the midline to the midline of each canine."
            }
        ]
    },
    "misc_ch39_acrylization": {
        "title": "Acrylization Explorer (OAS p500-502)",
        "types": [
            {
                "name": "Heat Cure",
                "badge": "Stable",
                "hemodynamics": "Minimal Porosity | Time Consuming",
                "summary": "Wax up, flask, dewax and acrylize like a prosthesis. Not routine."
            },
            {
                "name": "Salt and Pepper",
                "badge": "Self Cure",
                "hemodynamics": "Powder Then Monomer",
                "summary": "Four segments of the cast. Uneven thickness and high risk of porosity."
            },
            {
                "name": "Single Mix",
                "badge": "Self Cure",
                "hemodynamics": "Stringy Stage",
                "summary": "Mixed first, then adapted with a finger moistened with monomer."
            },
            {
                "name": "Thermoplastic Sheet",
                "badge": "Biostar",
                "hemodynamics": "220 C | Vacuum",
                "summary": "Uniform thickness and minimum polishing."
            }
        ]
    },
    "misc_ch40_basis_of_genetics": {
        "title": "Chromosomal Disorders Explorer (OAS p506)",
        "types": [
            {
                "name": "Polyploidy",
                "badge": "Numerical",
                "hemodynamics": "Full Extra Set",
                "summary": "An additional full set of chromosomes."
            },
            {
                "name": "Monosomy and Trisomy",
                "badge": "Numerical",
                "hemodynamics": "One Missing | One Added",
                "summary": "Monosomy: one autosome missing. Trisomy: addition of a single chromosome."
            },
            {
                "name": "Klinefelter's Syndrome",
                "badge": "Male",
                "hemodynamics": "Additional X",
                "summary": "Sex chromosome abnormality with additional X chromosomes."
            },
            {
                "name": "Turner's Syndrome",
                "badge": "Female",
                "hemodynamics": "One X Missing",
                "summary": "Sex chromosome abnormality with one X chromosome missing."
            },
            {
                "name": "Structural Disorders",
                "badge": "3 Types",
                "hemodynamics": "Translocation | Deletion | Ring",
                "summary": "Exchange of segments, loss of a segment, or both deleted ends sticking together."
            }
        ]
    },
    "misc_ch40_genetics_in_orthodontics": {
        "title": "Genetic Transmission and Study Explorer (OAS p505-508)",
        "types": [
            {
                "name": "Repetitive",
                "badge": "Pattern",
                "hemodynamics": "Immediate Family",
                "summary": "The same deviation recurs in the immediate family and its progenitors."
            },
            {
                "name": "Discontinuous",
                "badge": "Pattern",
                "hemodynamics": "Skips Generations",
                "summary": "The trait reappears over several generations but not continuously."
            },
            {
                "name": "Variable",
                "badge": "Pattern",
                "hemodynamics": "Related Malocclusions",
                "summary": "Different but related malocclusions in several generations."
            },
            {
                "name": "Twin Studies",
                "badge": "Method",
                "hemodynamics": "Monozygotic | Dizygotic",
                "summary": "Separate genetic from environmental influence."
            },
            {
                "name": "Pedigree Studies",
                "badge": "Most Common",
                "hemodynamics": "Family Tree",
                "summary": "Bimaxillary protrusion, missing teeth, high arched palate."
            },
            {
                "name": "Inbreeding",
                "badge": "Method",
                "hemodynamics": "Marriages Within the Family",
                "summary": "Shows dominant and recessive characteristics."
            }
        ]
    },
    "misc_ch41_computers_applications": {
        "title": "Uses of Computers Explorer (OAS p512-517)",
        "types": [
            {
                "name": "Administrative",
                "badge": "Runs the Clinic",
                "hemodynamics": "Appointments | Billing | Inventory",
                "summary": "Accounting, correspondence, insurance claims, referral information and missed appointment follow up."
            },
            {
                "name": "Clinical",
                "badge": "Treats the Patient",
                "hemodynamics": "Records | Cephalometrics | Growth Prediction",
                "summary": "Evaluation and planning, motivation, imaging, CAD and CAM appliance design."
            },
            {
                "name": "Other",
                "badge": "Teaches",
                "hemodynamics": "Education | Research | Presentations",
                "summary": "Survey data base, literature review and entertainment."
            },
            {
                "name": "E.D.P.R.",
                "badge": "Digital Record",
                "hemodynamics": "Retrieve | Duplicate | Transmit",
                "summary": "Electronic dental patient record replacing bulky paper records."
            }
        ]
    },
    "misc_ch41_computerized_cephalometrics": {
        "title": "Cephalometric Systems Explorer (OAS p517-519)",
        "types": [
            {
                "name": "JOE",
                "badge": "RMO",
                "hemodynamics": "Lateral or Frontal Tracings",
                "summary": "Ricketts, Jarabak, Steiner, Sassouni and Grummons analyses with a visual normal and a problem list."
            },
            {
                "name": "PorDios",
                "badge": "Denmark",
                "hemodynamics": "Digitizer | Video | Scanner",
                "summary": "Adjustable norms, eight languages and double digitization."
            },
            {
                "name": "Digi Graph",
                "badge": "Dolphin, USA",
                "hemodynamics": "Sonic Probe | No Radiation",
                "summary": "Records X, Y and Z co-ordinates from the skin; 14 analyses."
            },
            {
                "name": "NMR",
                "badge": "Imaging",
                "hemodynamics": "Magnetic Field | Radio Waves",
                "summary": "No ionizing radiation or dye; images through bone."
            }
        ]
    },
    "misc_ch42_adult_scope_diagnosis": {
        "title": "Adult Patient Explorer (OAS p521-526)",
        "types": [
            {
                "name": "Young Adult",
                "badge": "Comprehensive",
                "hemodynamics": "Missed Treatment as a Youth",
                "summary": "Now financially independent and seeking comprehensive treatment."
            },
            {
                "name": "Older Adult",
                "badge": "Adjunctive",
                "hemodynamics": "Other Dental Problems",
                "summary": "Needs tooth movement so that disease control and restoration of missing teeth become easier."
            },
            {
                "name": "Diagnosis",
                "badge": "Extra Films",
                "hemodynamics": "Periapical | Occlusal | TMJ",
                "summary": "Looks for dormant pathosis, buried roots, impactions, periodontal breakdown and atrophic changes."
            },
            {
                "name": "Contraindicated",
                "badge": "Barrer",
                "hemodynamics": "Skeletal | Disease | Bone Loss",
                "summary": "Also an unsatisfactory result, poor stability prognosis and lack of motivation."
            }
        ]
    },
    "misc_ch42_adult_treatment": {
        "title": "Adult Treatment Explorer (OAS p526-528)",
        "types": [
            {
                "name": "Adjunctive",
                "badge": "Limited Goals",
                "hemodynamics": "Part of the Arch | Short Time",
                "summary": "Uprighting, forced eruption and alignment to help other dental procedures."
            },
            {
                "name": "Comprehensive",
                "badge": "Over Six Months",
                "hemodynamics": "Low Force | Periodontal Care",
                "summary": "Similar to adolescents, with esthetic, comfortable and simple appliances."
            },
            {
                "name": "Surgical",
                "badge": "Team Approach",
                "hemodynamics": "Maxilla | Mandible | Both",
                "summary": "Orthognathic surgery with orthodontic therapy, since adults no longer grow."
            },
            {
                "name": "Retention",
                "badge": "Planned Early",
                "hemodynamics": "Removable | Operative | Fixed",
                "summary": "Long term fixed retainers when lip, tongue or cheek activity is abnormal."
            }
        ]
    },
    "intro_ch01_definition_aims_scope": {
        "title": "Orthodontic Services Explorer (OAS p21-22)",
        "types": [
            {
                "name": "Preventive Orthodontics",
                "badge": "Before Onset",
                "hemodynamics": "Normal for That Age",
                "summary": "Actions taken to preserve the integrity of what appears normal for that age."
            },
            {
                "name": "Interceptive Orthodontics",
                "badge": "Early Stage",
                "hemodynamics": "Eliminate | Reduce Severity",
                "summary": "Prevents a full fledged malocclusion that may require long term treatment later."
            },
            {
                "name": "Corrective Orthodontics",
                "badge": "Established",
                "hemodynamics": "Fully Established Malocclusion",
                "summary": "Procedures undertaken to correct a fully established malocclusion."
            },
            {
                "name": "Surgical Orthodontics",
                "badge": "Adjunct",
                "hemodynamics": "Etiologic Factor | Severe Deformity",
                "summary": "Undertaken in conjunction with or as an adjunct to orthodontic treatment."
            }
        ]
    },
    "intro_ch01_history_of_orthodontics": {
        "title": "Pioneers of Orthodontics Explorer (OAS p22-24)",
        "types": [
            {
                "name": "Pierre Fauchard",
                "badge": "1723",
                "hemodynamics": "Bandelette | Arch Expansion",
                "summary": "Founder of modern dentistry; probably the first orthodontic appliance."
            },
            {
                "name": "Norman Kingsley",
                "badge": "Extra-Oral Force",
                "hemodynamics": "Cleft Palate Pioneer",
                "summary": "First to use extra-oral force to correct protruding teeth."
            },
            {
                "name": "Edward H. Angle",
                "badge": "1855 - 1930",
                "hemodynamics": "Classification | Edgewise | School",
                "summary": "Father of Modern Orthodontics; retained the whole complement of teeth."
            },
            {
                "name": "Calvin Case",
                "badge": "1847 - 1923",
                "hemodynamics": "Extraction | Facial Improvement",
                "summary": "Critic of Angle's philosophy of arch expansion."
            },
            {
                "name": "Broadbent and Hofarath",
                "badge": "1931",
                "hemodynamics": "Cephalometric Radiography",
                "summary": "Standardised the head in relation to the film and X ray source."
            },
            {
                "name": "Lawrence Andrews",
                "badge": "Early Seventies",
                "hemodynamics": "Straight Wire Appliance",
                "summary": "Preadjusted brackets programmed for all three planes of space."
            }
        ]
    },
    "growth_ch02_definitions_factors_concepts": {
        "title": "Scammon's Tissues Explorer (OAS p28)",
        "types": [
            {
                "name": "Lymphoid",
                "badge": "Almost 200%",
                "hemodynamics": "Late Childhood Peak | Involutes by 18",
                "summary": "Adaptation to protect children from infection."
            },
            {
                "name": "Neural",
                "badge": "Early",
                "hemodynamics": "Almost Adult by 6-7 Years",
                "summary": "Very little growth afterwards; facilitates intake of further knowledge."
            },
            {
                "name": "General",
                "badge": "S Shaped",
                "hemodynamics": "Rapid to 2-3 | Slow 3-10 | Rapid to 18-20",
                "summary": "Muscles, bones and other organs."
            },
            {
                "name": "Genital",
                "badge": "Late",
                "hemodynamics": "Negligible Until Puberty",
                "summary": "Grows rapidly at puberty to adult size, then ceases."
            }
        ]
    },
    "growth_ch02_methods_of_studying_growth": {
        "title": "Growth Study Methods Explorer (OAS p29-32)",
        "types": [
            {
                "name": "Longitudinal Study",
                "badge": "Same Sample",
                "hemodynamics": "Years or Decades | Expensive",
                "summary": "Shows the specific developmental pattern of an individual."
            },
            {
                "name": "Cross-Sectional Study",
                "badge": "Different Samples",
                "hemodynamics": "Short | Large Sample | Repeatable",
                "summary": "Less expensive than longitudinal studies."
            },
            {
                "name": "Vital Staining",
                "badge": "Belchier",
                "hemodynamics": "Alizarin | Tetracycline | Lead Acetate",
                "summary": "Dyes incorporated in bone show site, direction, duration and amount of growth."
            },
            {
                "name": "Implants",
                "badge": "Bjork, 1969",
                "hemodynamics": "Tantalum | 1.5 mm x 0.5 mm",
                "summary": "Radiographic reference points for serial radiographs."
            },
            {
                "name": "Radioisotopes",
                "badge": "In Vivo Markers",
                "hemodynamics": "Technetium | Calcium | Potassium",
                "summary": "Detected later by the radioactivity they emit."
            },
            {
                "name": "Natural Markers",
                "badge": "Histological",
                "hemodynamics": "Nutrient Canals | Arrest Lines | Trabeculae",
                "summary": "Show deposition, resorption and remodeling on serial radiographs."
            }
        ]
    },
    "growth_ch02_bone_growth_osteogenesis": {
        "title": "Bone Growth Explorer (OAS p32-34)",
        "types": [
            {
                "name": "Cortical Drift",
                "badge": "Surface",
                "hemodynamics": "Deposition | Resorption",
                "summary": "Growth movement towards the depositing surface."
            },
            {
                "name": "Primary Displacement",
                "badge": "Own Growth",
                "hemodynamics": "Tuberosity | Forward and Downward",
                "summary": "The bone is displaced as a result of its own growth."
            },
            {
                "name": "Secondary Displacement",
                "badge": "Adjacent Bone",
                "hemodynamics": "Cranial Base | Forward and Downward",
                "summary": "Displaced by growth and enlargement of an adjacent bone."
            },
            {
                "name": "Endochondral Bone",
                "badge": "Cartilage Model",
                "hemodynamics": "Primary | Secondary Areolae",
                "summary": "Cartilaginous model subsequently replaced by bone."
            },
            {
                "name": "Intra-Membranous Bone",
                "badge": "Fibrous Membrane",
                "hemodynamics": "Collagen | Osteoid | Lamella",
                "summary": "Bone is laid down directly in a fibrous membrane."
            }
        ]
    },
    "growth_ch02_theories_of_growth": {
        "title": "Theories of Growth Explorer (OAS p34-38)",
        "types": [
            {
                "name": "Genetic Theory",
                "badge": "Earliest",
                "hemodynamics": "Pre-planned",
                "summary": "All growth is controlled by genetic influence."
            },
            {
                "name": "Sutural Theory",
                "badge": "Sicher",
                "hemodynamics": "Paired Parallel Sutures",
                "summary": "Sutures push the naso-maxillary complex forwards to pace the mandible."
            },
            {
                "name": "Cartilaginous Theory",
                "badge": "James Scott",
                "hemodynamics": "Nasal Septum | Condyles",
                "summary": "Cartilage and periosteum hold the growth control; sutures are secondary."
            },
            {
                "name": "Functional Matrix",
                "badge": "Melvin Moss",
                "hemodynamics": "Periosteal | Capsular",
                "summary": "Skeletal growth is a secondary response to non-skeletal tissues and spaces."
            },
            {
                "name": "Multi-factorial Theory",
                "badge": "van Limborgh, 1970",
                "hemodynamics": "Five Factors | Six Points",
                "summary": "Combines elements of the three popular theories."
            },
            {
                "name": "Expanding V",
                "badge": "Enlow",
                "hemodynamics": "Inner Deposition | Outer Resorption",
                "summary": "Growth towards the wide ends of the V."
            },
            {
                "name": "Counterpart Principle",
                "badge": "Enlow",
                "hemodynamics": "Amount | Direction | Time",
                "summary": "Balanced growth when part and counterpart enlarge to the same extent."
            }
        ]
    },
    "growth_ch03_cranial_base": {
        "title": "Synchondroses Explorer (OAS p48-49)",
        "types": [
            {
                "name": "Spheno-occipital",
                "badge": "Most Important",
                "hemodynamics": "Active to 12-15 | Fused by 20",
                "summary": "Pressure adapted; two epiphyseal plates back to back; carries the anterior cranium forwards."
            },
            {
                "name": "Spheno-ethmoid",
                "badge": "5-25 Years",
                "hemodynamics": "Sphenoid | Ethmoid",
                "summary": "Cartilaginous band believed to ossify by 5-25 years."
            },
            {
                "name": "Inter-sphenoid",
                "badge": "At Birth",
                "hemodynamics": "Two Parts of Sphenoid",
                "summary": "Believed to ossify at birth."
            },
            {
                "name": "Intra-occipital",
                "badge": "3-5 Years",
                "hemodynamics": "Within the Occipital Bone",
                "summary": "Ossifies by 3-5 years of age."
            }
        ]
    },
    "growth_ch03_prenatal_maxilla_palate": {
        "title": "Facial Processes Explorer (OAS p44-45)",
        "types": [
            {
                "name": "Fronto-nasal Process",
                "badge": "Above",
                "hemodynamics": "Forebrain Mesoderm | Premaxilla",
                "summary": "Overlaps the upper part of the stomodeum; divided by the nasal pits."
            },
            {
                "name": "Maxillary Process",
                "badge": "Either Side",
                "hemodynamics": "Bud of the Mandibular Arch",
                "summary": "Gives off the palatal shelves."
            },
            {
                "name": "Mandibular Process",
                "badge": "Below",
                "hemodynamics": "Fuses in the Midline",
                "summary": "Forms the lower lip and lower jaw."
            },
            {
                "name": "Medial and Lateral Nasal Processes",
                "badge": "Nasal Pits",
                "hemodynamics": "Placodes Sink to Pits",
                "summary": "The two parts of the fronto-nasal process."
            },
            {
                "name": "Palatal Shelves",
                "badge": "Seventh Week",
                "hemodynamics": "Vertical to Horizontal",
                "summary": "Form the palate behind the premaxillary region."
            }
        ]
    },
    "growth_ch03_prenatal_mandible": {
        "title": "Prenatal Mandible Explorer (OAS p45-47)",
        "types": [
            {
                "name": "Meckel's Cartilage",
                "badge": "41st - 45th Day",
                "hemodynamics": "Otic Capsule to Symphysis",
                "summary": "Template for the mandible; a major portion disappears."
            },
            {
                "name": "Body and Ramus",
                "badge": "6th Week",
                "hemodynamics": "Intramembranous | Lateral to Meckel's",
                "summary": "One centre for each half at the mental and incisive bifurcation."
            },
            {
                "name": "Condylar Cartilage",
                "badge": "5th - 14th Week",
                "hemodynamics": "Cone Shaped | Persists Above",
                "summary": "Fuses with the ramus by about 4 months."
            },
            {
                "name": "Coronoid Cartilage",
                "badge": "10-14 Weeks",
                "hemodynamics": "Temporalis | Disappears Before Birth",
                "summary": "Incorporated into the intramembranous bone of the ramus."
            },
            {
                "name": "Mental Region",
                "badge": "7th Month",
                "hemodynamics": "Mental Ossicles",
                "summary": "Incorporated when the symphysis ossifies in the first year."
            }
        ]
    },
    "growth_ch03_postnatal_maxilla": {
        "title": "Maxillary Growth Explorer (OAS p49-51)",
        "types": [
            {
                "name": "Secondary Displacement",
                "badge": "Passive",
                "hemodynamics": "Cranial Base | Middle Fossa",
                "summary": "Downward and forward; important in the primary dentition years."
            },
            {
                "name": "Primary Displacement",
                "badge": "Own Growth",
                "hemodynamics": "Tuberosity",
                "summary": "Forward movement equals posterior lengthening."
            },
            {
                "name": "Sutural Growth",
                "badge": "Tension Related",
                "hemodynamics": "Five Oblique Parallel Sutures",
                "summary": "New bone forms on either side as space opens."
            },
            {
                "name": "Palatal Descent",
                "badge": "Remodeling",
                "hemodynamics": "Nasal Resorption | Oral Deposition",
                "summary": "Net downward shift increases maxillary height."
            },
            {
                "name": "Widening of the Face",
                "badge": "Zygomatic Arch",
                "hemodynamics": "Lateral Deposition | Medial Resorption",
                "summary": "The face enlarges in width."
            }
        ]
    },
    "growth_ch03_postnatal_mandible": {
        "title": "Mandibular Growth Explorer (OAS p51-54)",
        "types": [
            {
                "name": "Ramus",
                "badge": "Drifts Back",
                "hemodynamics": "Anterior Resorption | Posterior Deposition",
                "summary": "Accommodates muscles, pharyngeal space and body lengthening."
            },
            {
                "name": "Body",
                "badge": "Lengthens",
                "hemodynamics": "Former Ramal Bone",
                "summary": "Makes room for erupting permanent molars."
            },
            {
                "name": "Lingual Tuberosity",
                "badge": "Growth Site",
                "hemodynamics": "Boundary of Ramus and Body",
                "summary": "Made prominent by the lingual fossa below it."
            },
            {
                "name": "Chin",
                "badge": "Human Characteristic",
                "hemodynamics": "Deposition | Resorption Above",
                "summary": "Point B is the deepest point of the concavity above it."
            },
            {
                "name": "Condyle",
                "badge": "Peak 12 1/2 - 14 Years",
                "hemodynamics": "Push | Carry Away",
                "summary": "Growth now thought to follow soft tissue growth secondarily."
            },
            {
                "name": "Coronoid Process",
                "badge": "V Principle",
                "hemodynamics": "Propeller-Like Twist",
                "summary": "Lingual side faces posteriorly, superiorly and medially."
            }
        ]
    },
    "growth_ch04_tooth_development_gum_pads": {
        "title": "Stages of Tooth Development Explorer (OAS p55-58)",
        "types": [
            {
                "name": "Bud Stage",
                "badge": "Initial",
                "hemodynamics": "Low Columnar | Polygonal Cells",
                "summary": "Dental papilla and dental sac condense but are not well defined."
            },
            {
                "name": "Cap Stage",
                "badge": "Invagination",
                "hemodynamics": "Outer | Inner Enamel Epithelium",
                "summary": "Central cells form the stellate reticulum."
            },
            {
                "name": "Bell Stage",
                "badge": "Differentiation",
                "hemodynamics": "Ameloblasts | Odontoblasts",
                "summary": "Stratum intermedium appears; dentino-enamel junction is outlined."
            },
            {
                "name": "Root Formation",
                "badge": "Hertwig's Sheath",
                "hemodynamics": "Outer and Inner Epithelium Join",
                "summary": "Starts when dentin and enamel reach the future cemento-enamel junction."
            },
            {
                "name": "Gum Pads",
                "badge": "At Birth",
                "hemodynamics": "Ten Segments | Lateral Sulcus",
                "summary": "Complete overjet all around with an anterior infantile open bite."
            }
        ]
    },
    "growth_ch04_deciduous_permanent_chronology": {
        "title": "Deciduous Dentition Explorer (OAS p59-60)",
        "types": [
            {
                "name": "Physiological Spaces",
                "badge": "Developmental",
                "hemodynamics": "Between Deciduous Teeth",
                "summary": "Their absence indicates that crowding may occur later."
            },
            {
                "name": "Primate Spaces",
                "badge": "Simian | Anthropoid",
                "hemodynamics": "Mesial to Upper C | Distal to Lower C",
                "summary": "Help in placement of the opposing canine cusps."
            },
            {
                "name": "Flush Terminal Plane",
                "badge": "Normal",
                "hemodynamics": "Same Vertical Plane",
                "summary": "Distal surfaces of the second deciduous molars coincide."
            },
            {
                "name": "Deep Bite",
                "badge": "Transient",
                "hemodynamics": "Upright Incisors",
                "summary": "Reduced by molar eruption, attrition and forward mandibular growth."
            }
        ]
    },
    "growth_ch04_mixed_dentition": {
        "title": "Mixed Dentition Explorer (OAS p60-66)",
        "types": [
            {
                "name": "Flush Terminal Plane",
                "badge": "End On",
                "hemodynamics": "3 - 5 mm Shift to Class I",
                "summary": "Needs spaces in the lower arch and differential mandibular growth."
            },
            {
                "name": "Mesial Step",
                "badge": "Class I or III",
                "hemodynamics": "Early Forward Mandibular Growth",
                "summary": "Becomes Class III if forward growth persists."
            },
            {
                "name": "Distal Step",
                "badge": "Class II",
                "hemodynamics": "Lower Second Molar More Distal",
                "summary": "Erupting permanent molars may be in Class II."
            },
            {
                "name": "Incisal Liability",
                "badge": "7 mm | 5 mm",
                "hemodynamics": "Spaces | Inter-canine Width | Inclination",
                "summary": "Difference between space needed and available for the incisors."
            },
            {
                "name": "Leeway Space of Nance",
                "badge": "1.8 mm | 3.4 mm",
                "hemodynamics": "Canines and Premolars",
                "summary": "Greater in the mandibular arch; used by the lower molars."
            },
            {
                "name": "Ugly Duckling Stage",
                "badge": "8 - 9 Years",
                "hemodynamics": "Broadbent | Self Correcting",
                "summary": "Erupting canines displace the incisor roots mesially."
            }
        ]
    },
    "growth_ch05_oral_functions": {
        "title": "Oral Functions Explorer (OAS p67-70)",
        "types": [
            {
                "name": "Infantile Swallow",
                "badge": "Moyers",
                "hemodynamics": "Jaws Apart | Tongue Between Gum Pads",
                "summary": "Guided by sensory interchange between the lips and tongue."
            },
            {
                "name": "Mature Swallow",
                "badge": "After 1 Year",
                "hemodynamics": "Teeth in Occlusion | Tongue Within Arches",
                "summary": "Appears gradually as the buccal primary teeth erupt."
            },
            {
                "name": "Mastication",
                "badge": "Murphy",
                "hemodynamics": "Six Phases",
                "summary": "Preparatory, food contact, crushing, tooth contact, guiding, centric occlusion."
            },
            {
                "name": "Mouth Breathing",
                "badge": "Nasal Obstruction",
                "hemodynamics": "Low Mandible | Low Tongue",
                "summary": "Muscular balance is lost; maxillary arch narrows with posterior cross bite."
            },
            {
                "name": "Speech",
                "badge": "Learned",
                "hemodynamics": "Phonation | Articulation",
                "summary": "Speech defects are rarely a cause for malocclusion."
            }
        ]
    },
    "growth_ch05_buccinator_trajectories": {
        "title": "Trajectories of Force Explorer (OAS p71-72)",
        "types": [
            {
                "name": "Fronto-Nasal Buttress",
                "badge": "Vertical",
                "hemodynamics": "Incisors | Canines | First Premolar",
                "summary": "Along the piriform aperture and nasal crest to the frontal bone."
            },
            {
                "name": "Malar-Zygomatic Buttress",
                "badge": "Vertical",
                "hemodynamics": "Buccal Teeth | Three Pathways",
                "summary": "Zygomatic arch; lateral orbital wall; lower orbital margin."
            },
            {
                "name": "Pterygoid Buttress",
                "badge": "Vertical",
                "hemodynamics": "Second and Third Molars",
                "summary": "Transmits stress to the base of the skull."
            },
            {
                "name": "Mandibular Trajectory",
                "badge": "Condyle to Condyle",
                "hemodynamics": "Along the Symphysis",
                "summary": "Vertical trajectories radiate below the roots; lower border and mylohyoid ridges are buttresses."
            },
            {
                "name": "Buccinator Mechanism",
                "badge": "Muscle Band",
                "hemodynamics": "Lips | Buccinator | Superior Constrictor",
                "summary": "Opposed from within by the tongue."
            }
        ]
    },
    "occ_ch08_classification_heredity": {
        "title": "Etiology Classification Explorer (OAS p99-101)",
        "types": [
            {
                "name": "Graber",
                "badge": "General | Local",
                "hemodynamics": "Eight General | Eleven Local",
                "summary": "Based on whether the whole body or only nearby teeth are affected."
            },
            {
                "name": "Moyer",
                "badge": "Seven Heads",
                "hemodynamics": "Heredity to Malnutrition",
                "summary": "Heredity, developmental defects, trauma, physical agents, habits, diseases, malnutrition."
            },
            {
                "name": "White and Gardiner",
                "badge": "Three Groups",
                "hemodynamics": "Dental Base | Pre-eruption | Post-eruption",
                "summary": "Groups causes by the dental base and the time of eruption."
            },
            {
                "name": "Lundstrom",
                "badge": "Heredity",
                "hemodynamics": "Eight Traits",
                "summary": "Tooth size, shape and number, arch dimensions, crowding, overjet, inter-arch variations, frenum."
            }
        ]
    },
    "occ_ch08_general_factors": {
        "title": "General Factors Explorer (OAS p101-113)",
        "types": [
            {
                "name": "Congenital Syphilis",
                "badge": "Congenital",
                "hemodynamics": "Hutchinson's Incisors | Mulberry Molars",
                "summary": "Enamel deficiencies, decay, small maxilla, anterior cross bite."
            },
            {
                "name": "Cleidocranial Dysostosis",
                "badge": "Congenital",
                "hemodynamics": "Absent Clavicle | Extra Teeth",
                "summary": "Over retained deciduous teeth, retarded eruption, short thin roots."
            },
            {
                "name": "Postnatal Injury",
                "badge": "Environment",
                "hemodynamics": "Forceps | Condylar Fracture | Scar",
                "summary": "Ankylosis, asymmetry and restricted growth."
            },
            {
                "name": "Hypothyroidism",
                "badge": "Endocrine",
                "hemodynamics": "Delayed Eruption | Crowding",
                "summary": "Deciduous teeth over-retained; delayed calcification."
            },
            {
                "name": "Hyperthyroidism",
                "badge": "Endocrine",
                "hemodynamics": "Early Eruption | Osteoporosis",
                "summary": "Osteoporosis contra-indicates orthodontic treatment."
            },
            {
                "name": "Posture",
                "badge": "Not Proved",
                "hemodynamics": "Chin on Hand | Chin on Chest",
                "summary": "Associated with mandibular deficiency; accentuates other malocclusions."
            }
        ]
    },
    "occ_ch08_local_factors": {
        "title": "Local Factors Explorer (OAS p103-112)",
        "types": [
            {
                "name": "Extra Teeth",
                "badge": "Number",
                "hemodynamics": "Mesiodens | Supplemental",
                "summary": "Crowding, rotation, non-eruption and risk of cystic change."
            },
            {
                "name": "Missing Teeth",
                "badge": "Number",
                "hemodynamics": "Third Molars | Upper Laterals",
                "summary": "Spacing, migration and over-retained deciduous teeth."
            },
            {
                "name": "Abnormal Frenum",
                "badge": "Soft Tissue",
                "hemodynamics": "Blanch Test | Notched Crest",
                "summary": "Keeps the maxillary central incisors apart."
            },
            {
                "name": "Premature Loss",
                "badge": "Deciduous",
                "hemodynamics": "Second Molar | Forward Shift",
                "summary": "Second premolar is impacted or deflected."
            },
            {
                "name": "Prolonged Retention",
                "badge": "Deciduous",
                "hemodynamics": "Hypothyroidism | Ankylosis | Non-vital",
                "summary": "Successors erupt lingually, palatally or are impacted."
            },
            {
                "name": "Ankylosis",
                "badge": "Submerged Tooth",
                "hemodynamics": "Root Fused to Bone",
                "summary": "Most often after trauma that perforates the periodontal membrane."
            }
        ]
    },
    "occ_ch09_thumb_sucking": {
        "title": "Thumb Sucking Explorer (OAS p115-120)",
        "types": [
            {
                "name": "Phase I",
                "badge": "First Three Years",
                "hemodynamics": "Normal | Sub-clinically Significant",
                "summary": "Usually terminates at the end of the phase."
            },
            {
                "name": "Phase II",
                "badge": "3 - 6 1/2 Years",
                "hemodynamics": "Clinically Significant",
                "summary": "Child is under great anxiety; start treatment of dental problems."
            },
            {
                "name": "Phase III",
                "badge": "Beyond Fourth or Fifth Year",
                "hemodynamics": "Intractable",
                "summary": "A psychologist might have to be consulted."
            },
            {
                "name": "Dental Effects",
                "badge": "Trident",
                "hemodynamics": "Proclination | Open Bite | Narrow Arch",
                "summary": "Severity depends on duration, frequency and intensity."
            },
            {
                "name": "Habit Breakers",
                "badge": "Mechanical",
                "hemodynamics": "Removable | Fixed",
                "summary": "Crib palatal to the maxillary incisors reminds the willing child."
            }
        ]
    },
    "occ_ch09_tongue_thrust": {
        "title": "Tongue Thrust Explorer (OAS p120-121)",
        "types": [
            {
                "name": "Simple Tongue Thrust",
                "badge": "Teeth in Contact",
                "hemodynamics": "Anterior Open Bite | Good Intercuspation",
                "summary": "Tongue thrusts forward to establish an anterior lip seal."
            },
            {
                "name": "Complex Tongue Thrust",
                "badge": "Teeth Apart",
                "hemodynamics": "Open Bite Diffuse or Absent",
                "summary": "Circumoral contraction without temporal muscle constriction."
            },
            {
                "name": "Type II",
                "badge": "Deforming Anterior",
                "hemodynamics": "Open Bite | Proclination | Crossbite",
                "summary": "Anterior open bite, anterior proclination, posterior crossbite."
            },
            {
                "name": "Type III",
                "badge": "Deforming Lateral",
                "hemodynamics": "Posterior Open Bite",
                "summary": "Also posterior crossbite and deep overbite."
            },
            {
                "name": "Management",
                "badge": "Two Steps",
                "hemodynamics": "Intercept | Correct",
                "summary": "Cribs or rakes, swallowing training and exercises, then appliances."
            }
        ]
    },
    "occ_ch09_mouth_breathing": {
        "title": "Mouth Breathing Explorer (OAS p122-124)",
        "types": [
            {
                "name": "Obstructive",
                "badge": "Type",
                "hemodynamics": "Polyps | Septum | Adenoids",
                "summary": "Complete or partial obstruction of the nasal passage."
            },
            {
                "name": "Habitual",
                "badge": "Type",
                "hemodynamics": "Unconscious",
                "summary": "Continues even though the obstruction is removed."
            },
            {
                "name": "Anatomic",
                "badge": "Type",
                "hemodynamics": "Short Upper Lip",
                "summary": "Lip morphology does not permit complete closure."
            },
            {
                "name": "Adenoid Facies",
                "badge": "Features",
                "hemodynamics": "Long Face | Narrow Arch",
                "summary": "Flaccid upper lip, blank face, posterior cross bite, gingivitis."
            },
            {
                "name": "Rapid Maxillary Expansion",
                "badge": "Management",
                "hemodynamics": "Wider Arch | More Air Flow",
                "summary": "Increases nasal air flow and decreases nasal air resistance."
            }
        ]
    },
    "occ_ch09_bruxism_lip_nail_biting": {
        "title": "Bruxism and Biting Habits Explorer (OAS p124-126)",
        "types": [
            {
                "name": "Bruxism",
                "badge": "Grinding",
                "hemodynamics": "Wear Facets | Muscle Pain",
                "summary": "Treated by counselling, occlusal adjustment and night guards."
            },
            {
                "name": "Lip Biting",
                "badge": "Lower Lip",
                "hemodynamics": "Proclined Uppers | Retroclined Lowers",
                "summary": "Intercepted with lip bumpers."
            },
            {
                "name": "Nail Biting",
                "badge": "Minor Effects",
                "hemodynamics": "Rotation | Wear | Crowding",
                "summary": "Does not produce gross malocclusion."
            },
            {
                "name": "Nut Notch",
                "badge": "Incisal Wear",
                "hemodynamics": "Hard Nuts",
                "summary": "Notch in the anteriors with mild irregularity."
            }
        ]
    },
    "occ_ch10_prevalence_hld_tpi": {
        "title": "Malocclusion Index Explorer (OAS p127-130)",
        "types": [
            {
                "name": "Prevalence in India",
                "badge": "19.6% to 90%",
                "hemodynamics": "Madras 1965 | Delhi 1968",
                "summary": "Low incidence of variation in molar relation."
            },
            {
                "name": "Ideal Index",
                "badge": "Seven Requirements",
                "hemodynamics": "Simple | Objective | Reproducible",
                "summary": "Listed by Jamison and McMillan."
            },
            {
                "name": "HLD Index",
                "badge": "Draker, 1960",
                "hemodynamics": "Seven Conditions | Boley Gauge",
                "summary": "Permanent dentition only; 13 and over is a physical handicap."
            },
            {
                "name": "Treatment Priority Index",
                "badge": "Grainger, 1967",
                "hemodynamics": "Ten Manifestations | Seven Syndromes",
                "summary": "Low 0 - 2.5, middle 2.5 - 4.5, high above 4.5."
            }
        ]
    },
    "occ_ch10_summary_of_indices": {
        "title": "Summary of Indices Explorer (OAS p130-132)",
        "types": [
            {
                "name": "Malalignment Index",
                "badge": "1959",
                "hemodynamics": "Vankirk | Pennel",
                "summary": "Displacement by 1.5 mm and rotation by 45 degrees."
            },
            {
                "name": "Occlusal Feature Index",
                "badge": "1961",
                "hemodynamics": "Poulton | Aaronson",
                "summary": "Lower crowding, interdigitation, overbite, overjet."
            },
            {
                "name": "Malocclusion Severity Estimate",
                "badge": "1960-61",
                "hemodynamics": "Grainger",
                "summary": "Seven measurements and six syndromes."
            },
            {
                "name": "Occlusal Index",
                "badge": "1966",
                "hemodynamics": "Summers",
                "summary": "Nine measurements, seven syndromes; separate forms for each dentition."
            },
            {
                "name": "Assessment Record",
                "badge": "1968",
                "hemodynamics": "Salzmann",
                "summary": "Intra-arch, interarch and six dento-facial deformities."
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
    {
        "id": "spot_ch07_lip_trap",
        "title": "Lower Lip Behind Proclined Upper Incisors",
        "clue": "Increased overjet with the lower lip cushioning the palatal aspect of the upper incisors and a short upper lip that fails to seal.",
        "diagnosis": "Lip trap in Angle's Class II division 1 malocclusion.",
        "viva_pearl": "Low tongue and unrestrained buccinator give a V-shaped upper arch (p89)."
    },
    {
        "id": "spot_ch07_div2",
        "title": "Retroclined Upper Centrals With Flared Laterals",
        "clue": "Class II molars, deep overbite, square arch, upper centrals tipped lingually and laterals overlapping them labially.",
        "diagnosis": "Angle's Class II division 2 malocclusion.",
        "viva_pearl": "Normal perioral muscles; may show a backward path of closure (p92)."
    },
    {
        "id": "spot_ch11_blanch_test",
        "title": "Upper Lip Stretched, Papilla Turns White",
        "clue": "Thick, low maxillary labial frenum with a midline diastema; stretching the lip upwards and outwards blanches the inter-dental papilla.",
        "diagnosis": "Positive blanch test: abnormal maxillary labial frenum.",
        "viva_pearl": "A low fibrous frenum prevents the central incisors approximating, predisposing to midline diastema (p145)."
    },
    {
        "id": "spot_ch11_mirror_test",
        "title": "Fogging on the Oral Side of a Double Mirror",
        "clue": "Double-sided mirror held between nose and mouth fogs on the oral side; anterior marginal gingivitis from open lip posture.",
        "diagnosis": "Mouth breathing.",
        "viva_pearl": "Other tests: cotton (butterfly), water retention, observation of external nares (p147)."
    },
    {
        "id": "spot_ch12_wits_class2",
        "title": "BO Behind AO on the Functional Occlusal Plane",
        "clue": "Perpendiculars from points A and B meet the occlusal plane through the overlapping premolar and molar cusps with BO lying behind AO.",
        "diagnosis": "Positive Wits reading: skeletal Class II tendency.",
        "viva_pearl": "Normal: males BO 1 mm ahead of AO, females coincide (p178)."
    },
    {
        "id": "spot_ch13_ulnar_sesamoid",
        "title": "First Mineralization of the Ulnar Sesamoid of the Thumb",
        "clue": "Hand-wrist film showing initial mineralization of the ulnar sesamoid with increased ossification of the hamular process of the hamate.",
        "diagnosis": "Bjork, Grave and Brown stage 4: beginning of the pubertal growth spurt.",
        "viva_pearl": "Ages (Schopf): males 13.0 y, females 10.6 y (p182)."
    },
    {
        "id": "spot_ch15_hyalinization",
        "title": "Cell-Free Glassy PDL Next to the Root on the Pressure Side",
        "clue": "Compressed periodontal ligament with pycnotic or absent nuclei, a cell-free eosinophilic mass and osteoclasts in the marrow spaces behind it.",
        "diagnosis": "Hyalinization with undermining (rearward) resorption from excessive force.",
        "viva_pearl": "PDL hyalinization is reversible; osteoclasts appear in marrow spaces after 20-30 hours (p204)."
    },
    {
        "id": "spot_ch17_sved",
        "title": "Upper Removable Plate With Anterior Ramp and Incisal Capping",
        "clue": "Upper acrylic plate with an inclined plane behind the incisors and acrylic covering the incisal edges; mandible glides forward on closure.",
        "diagnosis": "Sved appliance - reinforcement of maxillary anchorage.",
        "viva_pearl": "Stretched mandibular retractors push the mandible against the plane, giving a distal force on the maxillary teeth (p226)."
    },
    {
        "id": "spot_ch19_submerged",
        "title": "Deciduous Second Molar Below the Occlusal Level",
        "clue": "Lower deciduous second molar sits below its neighbours and does not shed; no periodontal ligament space on the radiograph.",
        "diagnosis": "Ankylosed (submerged) deciduous molar.",
        "viva_pearl": "It does not resorb and blocks or deflects the premolar; remove surgically at an appropriate time (p236-237)."
    },
    {
        "id": "spot_ch19_band_loop",
        "title": "Band on a Molar With a Wire Loop Crossing the Gap",
        "clue": "Banded tooth distal to a single-tooth space with a thick soldered wire loop resting on the tooth mesial to it.",
        "diagnosis": "Band and loop space maintainer.",
        "viva_pearl": "Unilateral, posterior, single tooth lost; use a crown if the abutment is carious, hypoplastic or pulpotomized (p241)."
    },
    {
        "id": "spot_ch19_nance",
        "title": "Palatal Wire With an Acrylic Button",
        "clue": "Wire from banded upper molars ending in an acrylic button on the anterior palate, clear of the incisors.",
        "diagnosis": "Nance holding arch.",
        "viva_pearl": "0.036 inch hard stainless steel wire; prevents mesial migration of the upper molars (p242)."
    },
    {
        "id": "spot_ch20_gerber",
        "title": "U Shaped Wire With Coil Springs on a Banded Molar",
        "clue": "Banded first molar with a U tube on its mesial side; a U rod with compressed open coil springs rests on the tooth in front.",
        "diagnosis": "Gerber space regainer.",
        "viva_pearl": "Distalizes the first molar; best before the second molar erupts (p253-254)."
    },
    {
        "id": "spot_ch20_recession",
        "title": "Crowded Mixed Dentition With Lower Incisor Recession",
        "clue": "Early mixed dentition, crowded incisors, localized gingival recession in the lower anterior region and no physiologic spacing.",
        "diagnosis": "Arch length deficiency: candidate for serial extraction.",
        "viva_pearl": "Deficiency should be not less than 5 - 7 mm in a Class I skeletal pattern (p246-247)."
    },
    {
        "id": "spot_ch21_pendulum",
        "title": "Palatal Acrylic Button With Two Helical Wires to the Molars",
        "clue": "Upper arch with a large palatal button and stainless steel wires, each with a helix, ending in sleeves on the palatal side of the molars.",
        "diagnosis": "Pendulum appliance for molar distalization.",
        "viva_pearl": "The modified Nance button gives anchorage; opening the helix activates it (p262-263)."
    },
    {
        "id": "spot_ch21_disc",
        "title": "Diamond-shaped Gap Between Lower Incisors and a One-sided Disc",
        "clue": "A disc abrasive on one side only is run between crowded lower incisors with a small space deficiency.",
        "diagnosis": "Proximal stripping (reproximation) with a safe sided carborundum disc.",
        "viva_pearl": "Only for 0 - 2.5 mm, not more than 50% of enamel, with fluoride afterwards (p257-258)."
    },
    {
        "id": "spot_ch22_diastema",
        "title": "Midline Gap Appearing During Screw Activation",
        "clue": "Child wearing a banded palatal screw appliance develops a gap between the upper central incisors within days.",
        "diagnosis": "Separation of the mid-palatal suture in rapid maxillary expansion.",
        "viva_pearl": "About half the screw opening; closes in 3 to 5 months by trans-septal fibre traction (p268)."
    },
    {
        "id": "spot_ch22_quad_helix",
        "title": "Palatal Wire With Four Coils Soldered to Molar Bands",
        "clue": "Fixed 0.038 inch palatal wire with two anterior and two posterior coils and long arms along the buccal teeth.",
        "diagnosis": "Quad helix.",
        "viva_pearl": "Slow expansion and molar rotation; can split the suture in the deciduous and early mixed dentition (p275)."
    },
    {
        "id": "spot_ch22_hyrax",
        "title": "Metal Screw With Wire Arms and No Acrylic",
        "clue": "Midline screw joined by heavy wires to bands on the first premolars and first molars, palate uncovered.",
        "diagnosis": "Hyrax expander (Hygienic Rapid Expander).",
        "viva_pearl": "Tooth borne; one 90 degree turn gives 0.18 mm (p270, p272)."
    },
    {
        "id": "spot_ch23_midline",
        "title": "Midline Shifted Towards a One-sided Extraction",
        "clue": "One premolar was removed on one side only; the dental midline has moved to that side.",
        "diagnosis": "Unbalanced extraction.",
        "viva_pearl": "A balancing extraction on the opposite side of the same arch prevents this (p286)."
    },
    {
        "id": "spot_ch23_blocked_lateral",
        "title": "Lower Lateral Incisor Entirely Lingual to the Arch",
        "clue": "Lateral incisor lies fully lingual while the central incisor and canine are in good contact.",
        "diagnosis": "Totally blocked out lower incisor: may be extracted.",
        "viva_pearl": "Otherwise avoid lower incisor extraction, as the inter-canine width narrows and the bite deepens (p280-281)."
    },
    {
        "id": "spot_ch24_bonded_retainer",
        "title": "Wire Bonded Behind the Front Teeth",
        "clue": "A thin wire fixed to the lingual surfaces of aligned anterior teeth, exerting no force.",
        "diagnosis": "Bonded retainer: a fixed passive appliance.",
        "viva_pearl": "Passive appliances mostly retain teeth moved to ideal location (p292-293)."
    },
    {
        "id": "spot_ch24_activator",
        "title": "Loose Acrylic Block With No Springs",
        "clue": "One-piece loose fitting removable appliance without active components, used in a growing child.",
        "diagnosis": "Activator: a removable myofunctional appliance.",
        "viva_pearl": "It harnesses the natural forces of the oro-facial musculature (p289, p293)."
    },
    {
        "id": "spot_ch25_adams",
        "title": "Molar Clasp With Two Arrowheads",
        "clue": "0.7 mm wire on a molar: two arrowheads in the proximal undercuts joined by a straight buccal bridge.",
        "diagnosis": "Adams clasp (Liverpool, universal, modified arrowhead).",
        "viva_pearl": "Bridge at 45 degrees to the long axis; made with Young's universal pliers (p298)."
    },
    {
        "id": "spot_ch25_roberts",
        "title": "Thin Labial Bow With Coils and Sleeves",
        "clue": "Labial bow with a coil mesial to each canine and the distal arms inside fine tubing.",
        "diagnosis": "Robert's retractor.",
        "viva_pearl": "0.5 mm wire, 3 mm coil; severe proclination with overjet over 4 mm (p305-306)."
    },
    {
        "id": "spot_ch25_z_spring",
        "title": "Two Small Coils Behind an Incisor",
        "clue": "Palatal spring with two coils lying perpendicular to the palatal surface of an in-standing incisor.",
        "diagnosis": "Z spring (double cantilever spring).",
        "viva_pearl": "0.5 mm wire; open both helices 2-3 mm; one only for rotation (p309-310)."
    },
    {
        "id": "spot_ch25_ant_bite_plane",
        "title": "Thickened Acrylic Behind Upper Incisors",
        "clue": "Lower incisors bite on the plate and the molars are held apart.",
        "diagnosis": "Anterior bite plane.",
        "viva_pearl": "Treats deep bite by selective eruption of the posterior teeth (p317)."
    },
    {
        "id": "spot_ch26_etched_enamel",
        "title": "Dull White Patch on a Dried Incisor",
        "clue": "After 45-60 seconds of acid and washing, the enamel looks matte and lightly frosted.",
        "diagnosis": "Properly etched enamel, ready for sealant.",
        "viva_pearl": "30-50% phosphoric acid; Buonocore, 1955; depth 20-25 microns (p325-327)."
    },
    {
        "id": "spot_ch26_ribbon_bracket",
        "title": "Bracket With a Vertical Slot and Brass Pin",
        "clue": "Narrow bracket holding a round wire with a small pin instead of a ligature.",
        "diagnosis": "Ribbon arch bracket with lock pin (Begg appliance).",
        "viva_pearl": "Permits labio-lingual and mesio-distal tipping (p328, p331)."
    },
    {
        "id": "spot_ch26_class2_elastic",
        "title": "Elastic From Lower Molar to Upper Canine Region",
        "clue": "Intermaxillary latex elastic running upwards and forwards.",
        "diagnosis": "Class II elastic.",
        "viva_pearl": "Reduces upper anterior proclination and moves the lower molars mesially (p334)."
    },
    {
        "id": "spot_ch26_kesling",
        "title": "Small Steel Spring Around a Contact",
        "clue": "Coil with a short arm below and a long arm above the contact.",
        "diagnosis": "Kesling's spring separator.",
        "viva_pearl": "Breaks the contact before banding (p338)."
    },
    {
        "id": "spot_ch27_screen",
        "title": "Curved Acrylic Shield in the Vestibule",
        "clue": "A tooth free acrylic shield that sits between the lips and teeth, with small holes in it.",
        "diagnosis": "Vestibular screen for a mouth breather.",
        "viva_pearl": "Newell, 1912; holes are closed in a phased manner (p353, p355)."
    },
    {
        "id": "spot_ch27_lip_bumper",
        "title": "Wire in Front of the Lower Incisors",
        "clue": "Thick wire from molar tube to molar tube, with anterior acrylic, not touching the teeth.",
        "diagnosis": "Lip bumper.",
        "viva_pearl": "0.9 mm wire, 0.93 mm tubes; the upper version is the Denholtz appliance (p355-356)."
    },
    {
        "id": "spot_ch27_activator",
        "title": "Single Loose Acrylic Block With a Labial Bow",
        "clue": "Upper and lower parts are one piece and the lower jaw must come forward to fit.",
        "diagnosis": "Activator.",
        "viva_pearl": "Andresen, 1908; bite usually 4-5 mm forward (p356-357)."
    },
    {
        "id": "spot_ch27_frankel",
        "title": "Large Buccal Shields and Small Lower Lip Pads",
        "clue": "Acrylic lies in the vestibule and hardly touches the teeth.",
        "diagnosis": "Functional regulator 2 of Frankel.",
        "viva_pearl": "Lip pads are called Pellots; shields give periosteal pull (p367-368)."
    },
    {
        "id": "spot_ch27_twin_block",
        "title": "Two Plates With Matching Slopes",
        "clue": "Upper and lower removable plates whose posterior blocks meet at an angle.",
        "diagnosis": "Twin block appliance.",
        "viva_pearl": "45 degree interlock; lower ball clasps (p375)."
    },
    {
        "id": "spot_ch27_herbst",
        "title": "Metal Tube and Rod Between the Arches",
        "clue": "Telescopic arm from the upper first molar to the lower first premolar on each side.",
        "diagnosis": "Herbst appliance.",
        "viva_pearl": "Reintroduced by Pancherz, 1979; breaks most in the lower premolar area (p376, p379)."
    },
    {
        "id": "spot_ch28_face_bow",
        "title": "Two Joined Metal Bows",
        "clue": "A thick outer wire with hooks, joined at the midline to a thinner inner wire with stops.",
        "diagnosis": "Face bow of a head gear.",
        "viva_pearl": "Outer 1.5 mm, inner 1.25 mm; the inner bow fits the upper first molar tubes (p384)."
    },
    {
        "id": "spot_ch28_cervical_headgear",
        "title": "Strap Around the Back of the Neck",
        "clue": "Elastic strap at the nape attached to the outer bow.",
        "diagnosis": "Cervical head gear.",
        "viva_pearl": "Extrudes upper molars; for low mandibular angle cases (p386)."
    },
    {
        "id": "spot_ch28_petit",
        "title": "Forehead Pad, Chin Cup and One Midline Rod",
        "clue": "A cross bar at mouth level carries elastics.",
        "diagnosis": "Petit type of face mask.",
        "viva_pearl": "Pull 15-20 degrees downward; about 450 gms per side (p390, p393)."
    },
    {
        "id": "spot_ch28_chin_cup",
        "title": "Cup on the Chin With a Strap to the Head Cap",
        "clue": "No attachment to the teeth; strap runs up and back.",
        "diagnosis": "Occipital pull chin cup.",
        "viva_pearl": "150-300 grams, raised to 450-700 grams per side (p393-394)."
    },
    {
        "id": "spot_ch29_root_torque",
        "title": "Upper Incisor Uprighted by Moving the Root Palatally",
        "clue": "A retroclined upper incisor in Class II division 2 on a mild skeletal base; the root apex moves palatally.",
        "diagnosis": "Palatal root torque.",
        "viva_pearl": "In a severe Class II base the incisors are first proclined to a division 1 pattern (p398)."
    },
    {
        "id": "spot_ch29_class2_molar_finish",
        "title": "Finished Case: Class II Molar, Class I Canine",
        "clue": "Upper premolar missing on each side, lower arch complete.",
        "diagnosis": "Class II treated with upper-only extraction.",
        "viva_pearl": "Lower-only extraction in Class III gives a Class III molar and Class I canine (p399)."
    },
    {
        "id": "spot_ch30_blanch_test",
        "title": "Upper Lip Pulled Outwards, Papilla Turns White",
        "clue": "Blanching palatal to the central incisors in a patient with a midline gap.",
        "diagnosis": "Positive blanch test: thick fleshy labial frenum.",
        "viva_pearl": "The radiograph shows notching of the interdental bone; treat by frenectomy (p404-406)."
    },
    {
        "id": "spot_ch30_split_labial_bow",
        "title": "Two Half Bows Crossing the Midline",
        "clue": "Each wire ends at the distal aspect of the opposite central incisor.",
        "diagnosis": "Split labial bow for midline diastema.",
        "viva_pearl": "0.7 mm hard stainless steel wire (p406)."
    },
    {
        "id": "spot_ch30_m_spring",
        "title": "M Shaped Wire With Three Helices",
        "clue": "The two legs sit in the central incisor brackets.",
        "diagnosis": "M spring for midline diastema.",
        "viva_pearl": "Activated by closing the helices (p407)."
    },
    {
        "id": "spot_ch30_rotation_wedge",
        "title": "Elastomeric Wedge Between Wire and Rotated Tooth",
        "clue": "Placed on one side of the bracket.",
        "diagnosis": "Rotation wedge.",
        "viva_pearl": "Other methods: resilient wire, elastic thread, couple, derotation spring in a vertical slot (p414)."
    },
    {
        "id": "spot_ch31_lip_trap",
        "title": "Lower Lip Resting Behind the Upper Incisors",
        "clue": "Proclined upper incisors, short upper lip, puckered chin.",
        "diagnosis": "Lip trap in Class II division 1.",
        "viva_pearl": "Lip seal must be restored to keep the corrected position (p415)."
    },
    {
        "id": "spot_ch31_div2_front",
        "title": "Laterals Overlapping Retroclined Centrals",
        "clue": "Deep bite, square face, pleasing straight profile.",
        "diagnosis": "Class II division 2 malocclusion.",
        "viva_pearl": "Backward path of closure; no abnormal muscle activity (p423)."
    },
    {
        "id": "spot_ch32_class3_profile",
        "title": "Concave Profile With a Prominent Chin",
        "clue": "Anterior crossbite, crowded upper arch and spaced lower arch.",
        "diagnosis": "Skeletal Class III malocclusion.",
        "viva_pearl": "Upper first molar mesio-buccal cusp lies between the lower first and second molars (p425)."
    },
    {
        "id": "spot_ch32_pseudo",
        "title": "Mandible Slides Forward on Closing",
        "clue": "Occlusal prematurities with habitual forward positioning of the mandible.",
        "diagnosis": "Pseudo Class III malocclusion.",
        "viva_pearl": "Caused by occlusal prematurities; improves when the cause is removed (p427, p432)."
    },
    {
        "id": "spot_ch33_box_elastics",
        "title": "Elastic Stretched Between Upper and Lower Anteriors",
        "clue": "Fixed appliance in a patient without vertical overlap in front.",
        "diagnosis": "Box elastics for anterior open bite.",
        "viva_pearl": "They extrude the anteriors; not advisable in severe skeletal open bite (p436)."
    },
    {
        "id": "spot_ch33_submerged_molar",
        "title": "Molar Below the Occlusal Level of Its Neighbours",
        "clue": "Local posterior open bite around one tooth.",
        "diagnosis": "Ankylosed (submerged) tooth in infraocclusion.",
        "viva_pearl": "Best treated with a crown to restore the occlusal level (p439-440)."
    },
    {
        "id": "spot_ch34_scissors_bite",
        "title": "Upper Posteriors Completely Buccal to the Lowers",
        "clue": "No occlusal contact between the upper and lower posterior teeth on that side.",
        "diagnosis": "Buccal non-occlusion (scissors bite).",
        "viva_pearl": "Lingual non-occlusion is the reverse (p442)."
    },
    {
        "id": "spot_ch34_catlan",
        "title": "Acrylic Slope Cemented on the Lower Incisors",
        "clue": "The upper incisor in crossbite slides on a 45 degree plane.",
        "diagnosis": "Catlan's appliance (lower anterior inclined plane).",
        "viva_pearl": "Beyond 6 weeks: anterior open bite from posterior supra-eruption (p447)."
    },
    {
        "id": "spot_ch34_quad_helix",
        "title": "Palatal Wire With Four Helices",
        "clue": "Expansion of the molar and premolar region.",
        "diagnosis": "Quad helix appliance.",
        "viva_pearl": "Dento-alveolar; skeletal in younger patients (p448)."
    },
    {
        "id": "spot_ch35_bite_plane",
        "title": "Hawley Type Plate With a Flat Ledge Behind the Upper Incisors",
        "clue": "Posterior teeth are held apart by 1.5 to 2 mm.",
        "diagnosis": "Anterior bite plane.",
        "viva_pearl": "Posteriors erupt; the height is gradually increased (p455)."
    },
    {
        "id": "spot_ch35_utility_arch",
        "title": "Arch Wire That Skips the Buccal Teeth",
        "clue": "Engages only the molar tube and the incisors; V bend in the buccal segment.",
        "diagnosis": "Utility arch.",
        "viva_pearl": "Intrusion, protraction or retraction of incisors (p456)."
    },
    {
        "id": "spot_ch36_kernahan_y",
        "title": "Y Shaped Chart With Nine Numbered Blocks",
        "clue": "Shaded boxes show the areas of the cleft; a small circle marks the junction.",
        "diagnosis": "Kernahan's stripped Y classification.",
        "viva_pearl": "Block 9 is the soft palate; 7 and 8 the hard palate behind the incisive foramen (p460-461)."
    },
    {
        "id": "spot_ch36_obturator",
        "title": "Acrylic Plate With Wire Wings for an Infant",
        "clue": "Fills the palatal cleft; the wings follow the cheeks and are taped.",
        "diagnosis": "Passive maxillary obturator.",
        "viva_pearl": "Gives a false roof for suckling and prevents arch collapse (p463)."
    },
    {
        "id": "spot_ch36_strapping",
        "title": "Tape Across the Upper Lip of an Infant With a Cleft",
        "clue": "Strapping runs across the premaxilla to the face or a head cap.",
        "diagnosis": "Presurgical orthopaedics by extra-oral strapping.",
        "viva_pearl": "The premaxilla is displaced in bilateral and the greater segment in unilateral clefts (p463-464)."
    },
    {
        "id": "spot_ch37_impacted_canine",
        "title": "Exposed Canine With a Button and Ligature Wire",
        "clue": "Crown uncovered up to the maximum height of contour; wire tied to the arch wire.",
        "diagnosis": "Surgical uncovering and orthodontic traction of an impacted canine.",
        "viva_pearl": "Favourable when the apex is close to its normal position (p469)."
    },
    {
        "id": "spot_ch37_pericision",
        "title": "Scalpel Passed Through the Gingival Sulcus Around a Derotated Tooth",
        "clue": "Blade reaches 2 mm apical to the alveolar crest.",
        "diagnosis": "Pericision (circumferential supra-crestal fibrotomy).",
        "viva_pearl": "Cuts trans-septal and alveolar crestal fibres (p472)."
    },
    {
        "id": "spot_ch37_mock_surgery",
        "title": "Cut Models Joined With Sticky Wax on an Articulator",
        "clue": "Segments moved to the desired position before the operation.",
        "diagnosis": "Mock surgery.",
        "viva_pearl": "Also used to prepare the occlusal splint (p478)."
    },
    {
        "id": "spot_ch38_hawley",
        "title": "Palatal Acrylic With Molar Clasps and a Short Labial Bow",
        "clue": "Bow runs from canine to canine with adjustment loops.",
        "diagnosis": "Hawley's retainer.",
        "viva_pearl": "Charles Hawley, 1920; most frequently used retainer (p484)."
    },
    {
        "id": "spot_ch38_begg",
        "title": "Retainer Wire That Curves Around the Last Molar",
        "clue": "No wire crosses between the canine and premolar.",
        "diagnosis": "Begg wrap-around retainer.",
        "viva_pearl": "Eliminates the risk of space opening up (p485)."
    },
    {
        "id": "spot_ch38_positioner",
        "title": "Rubber Like Appliance Covering Both Arches",
        "clue": "Spans the inter-occlusal space and part of the gingiva.",
        "diagnosis": "Kesling tooth positioner.",
        "viva_pearl": "1945; speech difficulty and TMJ risk (p486)."
    },
    {
        "id": "spot_ch39_spot_welder",
        "title": "Machine With Two Opposed Copper Electrodes",
        "clue": "Joins brackets and tubes to bands without a filler metal.",
        "diagnosis": "Orthodontic spot welder.",
        "viva_pearl": "Current for not more than 1/10th of a second (p495)."
    },
    {
        "id": "spot_ch39_study_model",
        "title": "Upper Cast With a Pointed Front, Lower Cast With a Curved Front",
        "clue": "The backs are flush and the bases are parallel to the occlusal plane.",
        "diagnosis": "Trimmed orthodontic study models.",
        "viva_pearl": "Anatomic to artistic portion 3:1 (p496)."
    },
    {
        "id": "spot_ch39_base_former",
        "title": "Rubber Mould Filled With Plaster",
        "clue": "The poured impression is inverted into it.",
        "diagnosis": "Rubber base former.",
        "viva_pearl": "The base sets for 30-60 minutes (p497)."
    },
    {
        "id": "spot_ch40_ring_chromosome",
        "title": "Chromosome in the Shape of a Ring",
        "clue": "Both ends deleted, then joined.",
        "diagnosis": "Ring chromosome.",
        "viva_pearl": "A structural disorder (p506)."
    },
    {
        "id": "spot_ch40_pedigree",
        "title": "Family Tree With One Trait Marked",
        "clue": "Affected members are followed through the generations.",
        "diagnosis": "Pedigree study.",
        "viva_pearl": "The most common of genetic studies (p508)."
    },
    {
        "id": "spot_ch41_digigraph",
        "title": "Probe Touched to the Skin of the Face With a Microphone Array",
        "clue": "Emits a sound and records X, Y and Z co-ordinates; no radiograph is taken.",
        "diagnosis": "Digi Graph (sonic digitizing).",
        "viva_pearl": "Dolphin Imaging Systems; 14 analyses (p518)."
    },
    {
        "id": "spot_ch42_bone_loss",
        "title": "Single Rooted Tooth With Reduced Alveolar Bone and a Low Centre of Resistance",
        "clue": "The same force on the crown now has a longer distance to the centre of resistance.",
        "diagnosis": "Apical shift of the centre of resistance in a periodontally compromised adult tooth.",
        "viva_pearl": "Reduce the force and increase the moment to force ratio (p524-525)."
    },
    {
        "id": "spot_ch01_triad",
        "title": "Triangle of Three Treatment Objectives",
        "clue": "Function, structure and looks at the three corners.",
        "diagnosis": "Jackson's triad.",
        "viva_pearl": "Functional efficiency, structural balance, esthetic harmony (p20)."
    },
    {
        "id": "spot_ch01_angle",
        "title": "Portrait Labelled Father of Modern Orthodontics",
        "clue": "Classification of malocclusion, pin and tube, edgewise appliance.",
        "diagnosis": "Edward Hartley Angle.",
        "viva_pearl": "1855 - 1930; advocated arch expansion for most patients (p23)."
    },
    {
        "id": "spot_ch02_scammon",
        "title": "Graph With Four Curves of Percentage of Adult Size",
        "clue": "One curve rises to almost 200% and then falls.",
        "diagnosis": "Scammon's growth curve; the high curve is lymphoid tissue.",
        "viva_pearl": "Neural tissue is almost adult by 6-7 years (p28)."
    },
    {
        "id": "spot_ch02_implant",
        "title": "Radiograph With Tiny Metal Pins in the Jaws",
        "clue": "Pins at the symphysis, body, ramus and palate.",
        "diagnosis": "Bjork's metallic implants.",
        "viva_pearl": "Tantalum, 1.5 mm long and 0.5 mm in diameter (p31)."
    },
    {
        "id": "spot_ch02_v",
        "title": "V Shaped Bone With Plus Signs on Its Inner Side",
        "clue": "Resorption marked on the outer side.",
        "diagnosis": "Enlow's expanding V principle.",
        "viva_pearl": "Growth is towards the wide ends of the V (p37)."
    },
    {
        "id": "spot_ch03_synchondrosis",
        "title": "Cartilage Band Between Sphenoid and Occipital Bones",
        "clue": "Like two epiphyseal plates back to back.",
        "diagnosis": "Spheno-occipital synchondrosis.",
        "viva_pearl": "Most important growth site of the cranial base (p48)."
    },
    {
        "id": "spot_ch03_shelves",
        "title": "Coronal Section With Shelves Beside the Tongue",
        "clue": "The shelves hang vertically downwards.",
        "diagnosis": "Palatal shelves before elevation.",
        "viva_pearl": "They become horizontal during the seventh week (p44)."
    },
    {
        "id": "spot_ch03_meckel",
        "title": "Curved Cartilage From Ear to Symphysis",
        "clue": "Bone is forming on its lateral side.",
        "diagnosis": "Meckel's cartilage.",
        "viva_pearl": "Persists as malleus, incus and ligaments (p46)."
    },
    {
        "id": "spot_ch04_gumpad",
        "title": "Toothless Horse-Shoe Ridge of a Newborn",
        "clue": "Pink, firm, crossed by grooves.",
        "diagnosis": "Gum pad.",
        "viva_pearl": "The groove between canine and first molar segments is the lateral sulcus (p58)."
    },
    {
        "id": "spot_ch04_primate",
        "title": "Deciduous Teeth With a Gap Mesial to the Upper Canine",
        "clue": "A matching gap is distal to the lower canine.",
        "diagnosis": "Primate spaces.",
        "viva_pearl": "Also called simian or anthropoid spaces (p59)."
    },
    {
        "id": "spot_ch04_ugly",
        "title": "Child of 8 - 9 Years With Diverging Upper Incisors",
        "clue": "Midline spacing, canines unerupted.",
        "diagnosis": "Ugly duckling stage.",
        "viva_pearl": "Self correcting; described by Broadbent (p66)."
    },
    {
        "id": "spot_ch05_trajectories",
        "title": "Skull Diagram With Arrows Rising From the Teeth",
        "clue": "Lines run to the frontal bone, zygoma and skull base.",
        "diagnosis": "Trajectories of force (buttresses of the maxilla).",
        "viva_pearl": "Fronto-nasal, malar-zygomatic and pterygoid (p71-72)."
    },
    {
        "id": "spot_ch05_ankyloglossia",
        "title": "Tongue Tied to the Floor of the Mouth",
        "clue": "Narrow maxillary arch and wide mandibular arch.",
        "diagnosis": "Ankyloglossia.",
        "viva_pearl": "The arch changes are due to the lowered tongue position (p70)."
    },
    {
        "id": "spot_ch08_mesiodens",
        "title": "Conical Tooth Between the Upper Central Incisors",
        "clue": "Adjacent central incisor is rotated.",
        "diagnosis": "Mesiodens.",
        "viva_pearl": "A frequently seen supernumerary tooth; may be single or paired (p104)."
    },
    {
        "id": "spot_ch08_frenum",
        "title": "Midline Diastema With a Thick Band to the Papilla",
        "clue": "The papilla turns pale on stretching the lip.",
        "diagnosis": "Abnormal maxillary labial frenum.",
        "viva_pearl": "Radiograph shows notching of the inter-dental alveolar crest (p109)."
    },
    {
        "id": "spot_ch08_submerged",
        "title": "Molar Lying Below the Occlusal Level",
        "clue": "Neighbouring teeth are at normal height.",
        "diagnosis": "Ankylosed (submerged) tooth.",
        "viva_pearl": "The root is fused to bone without a periodontal membrane (p112)."
    },
    {
        "id": "spot_ch09_callus",
        "title": "Child's Thumb With a Callus and a Very Clean Nail",
        "clue": "Upper incisors are proclined with an open bite.",
        "diagnosis": "Thumb sucking habit.",
        "viva_pearl": "Severity follows duration, frequency and intensity (p117-119)."
    },
    {
        "id": "spot_ch09_crib",
        "title": "Palatal Wire Crib Soldered to Molar Bands",
        "clue": "Lies behind the maxillary incisors.",
        "diagnosis": "Fixed habit breaker.",
        "viva_pearl": "A reminding appliance for thumb sucking and tongue thrust (p119-121)."
    },
    {
        "id": "spot_ch09_adenoid",
        "title": "Long Narrow Face With an Open Mouth",
        "clue": "Short flaccid upper lip and a blank expression.",
        "diagnosis": "Adenoid facies (mouth breathing).",
        "viva_pearl": "Expect a contracted upper arch and anterior marginal gingivitis (p122)."
    },
    {
        "id": "spot_ch09_nutnotch",
        "title": "V Shaped Notch on the Incisal Edge",
        "clue": "The patient cracks hard nuts with the front teeth.",
        "diagnosis": "Nut notch.",
        "viva_pearl": "Seen in certain countries of the Middle East (p125-126)."
    },
    {
        "id": "spot_ch10_boley",
        "title": "Sliding Gauge Scaled in Millimeters on a Study Model",
        "clue": "Used to record overjet and labio-lingual spread.",
        "diagnosis": "Boley gauge (HLD index).",
        "viva_pearl": "A score of 13 (tentative) and over is a physical handicap (p128-129)."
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
    {
        "id": "comp_class2_div1_div2",
        "title": "Class II Division 1 versus Division 2 (OAS p93)",
        "table": [
            ["Overjet / profile", "Div 1: increased, convex", "Div 2: decreased, straight or mildly convex"],
            ["Lips / muscles", "Div 1: short incompetent lips, increased mentalis and buccinator", "Div 2: normal lips and muscle activity"],
            ["Arch / palate", "Div 1: V shaped narrow, deep palate", "Div 2: U shaped square, normal depth"],
            ["Closure / face", "Div 1: normal path, normal or increased LFH, malar not prominent", "Div 2: backward path, decreased LFH, malar prominent"]
        ]
    },
    {
        "id": "comp_true_pseudo_class3",
        "title": "True versus Pseudo Class III (OAS p93)",
        "table": [
            ["True Class III", "Skeletal, genetic", "Large or forward mandible; small or retropositioned maxilla; combination"],
            ["Pseudo Class III", "Postural or habitual forward closure", "Occlusal prematurities; early loss of deciduous posteriors; enlarged adenoids"]
        ]
    },
    {
        "id": "comp_simon_planes",
        "title": "Simon's Planes (OAS p95-96)",
        "table": [
            ["Frankfort horizontal", "Vertical", "Attraction (closer) / abstraction (farther)"],
            ["Orbital", "Sagittal", "Retraction (closer) / protraction (farther)"],
            ["Mid-sagittal", "Transverse", "Contraction (closer) / distraction (away)"]
        ]
    },
    {
        "id": "comp_essential_supplemental_aids",
        "title": "Essential versus Supplemental Diagnostic Aids (OAS p133-134)",
        "table": [
            ["Essential", "All cases; simple, no expensive equipment", "Case history, examination, models, IOPA / bite wing / OPG, photographs"],
            ["Supplemental", "Not all cases; specialized equipment", "Cephalogram, occlusal, EMG, hand-wrist, endocrine tests, BMR, set-up, occlusograms"]
        ]
    },
    {
        "id": "comp_iopa_opg",
        "title": "IOPA versus Panoramic Radiograph (OAS p153-155)",
        "table": [
            ["IOPA", "Localized, excellent clarity, low dose", "Many films; not with gag reflex or trismus"],
            ["Panoramic", "Both arches, low exposure, no mouth opening needed", "Distortion; anterior inclination not seen; expensive"]
        ]
    },
    {
        "id": "comp_anb_wits",
        "title": "ANB Angle versus Wits Appraisal (OAS p172, p176-178)",
        "table": [
            ["ANB", "Norm 2 deg; measured at nasion", "Affected by nasion position and jaw rotation"],
            ["Wits", "Males BO 1 mm ahead of AO; females coincide", "Uses the functional occlusal plane; Class II positive, Class III negative"]
        ]
    },
    {
        "id": "comp_pont_linder_harth",
        "title": "Pont versus Linder Harth (OAS p196)",
        "table": [
            ["Pont (1909)", "CPV = SI x 100 / 80", "CMV = SI x 100 / 64"],
            ["Linder Harth", "CPV = SI x 100 / 85", "CMV = SI x 100 / 64"]
        ]
    },
    {
        "id": "comp_frontal_undermining",
        "title": "Frontal versus Undermining Resorption (OAS p201-204)",
        "table": [
            ["Frontal (direct)", "Physiologic / light force; vital PDL", "Alveolar plate immediately adjacent to the ligament"],
            ["Undermining (rearward)", "Extreme force; hyalinized PDL", "Marrow spaces and plate below, behind and above the hyalinized zone"]
        ]
    },
    {
        "id": "comp_controlled_uncontrolled_tipping",
        "title": "Controlled versus Uncontrolled Tipping (OAS p217)",
        "table": [
            ["Controlled tipping", "Centre of rotation at the apex", "Lingual crown movement, minimal labial root movement"],
            ["Uncontrolled tipping", "Centre of rotation apical to and close to centre of resistance", "Crown and root move in opposite directions"]
        ]
    },
    {
        "id": "comp_anchorage_demand",
        "title": "Maximum versus Moderate versus Minimum Anchorage (OAS p228)",
        "table": [
            ["Maximum", "Not more than 1/4th of extraction space lost", "Anchorage must be augmented"],
            ["Moderate", "1/4th to 1/2 of extraction space", "-"],
            ["Minimum", "More than half of extraction space", "Anchor teeth may move mesially"]
        ]
    },
    {
        "id": "comp_child_adult",
        "title": "Child versus Adult Orthodontic Patient (OAS p230-232)",
        "table": [
            ["Child", "Growth present; vascular cellular PDL; wide apical foramen", "Orthopaedic and myofunctional appliances; tolerates appliances"],
            ["Adult", "No growth; dense bone; narrow foramen; periodontal problems", "Tooth movement or surgery; esthetic appliances; better motivated"]
        ]
    },
    {
        "id": "comp_preventive_interceptive",
        "title": "Preventive versus Interceptive Orthodontics (OAS p233, p245)",
        "table": [
            ["Preventive", "In anticipation; dentition and occlusion normal", "Eliminates factors that may lead to malocclusion"],
            ["Interceptive", "Malocclusion has developed or is developing", "Stops it progressing into a more severe one"]
        ]
    },
    {
        "id": "comp_removable_fixed_sm",
        "title": "Removable versus Fixed Space Maintainers (OAS p238-241)",
        "table": [
            ["Removable", "Easy to clean; restores function and vertical dimension", "Needs co-operation; may be lost or broken"],
            ["Fixed", "Usable in unco-operative patients; jaw growth not hampered", "Decalcification under bands; expert skill needed"]
        ]
    },
    {
        "id": "comp_dewel_tweed",
        "title": "Dewel versus Tweed Serial Extraction (OAS p249-251)",
        "table": [
            ["Dewel", "C at 8-9 years, D a year later, then erupting 4", "Three steps; modified form enucleates 4 with D"],
            ["Tweed", "D around 8 years, then 4 and C simultaneously", "Two steps; Nance method is similar"]
        ]
    },
    {
        "id": "comp_anterior_crossbites",
        "title": "Types of Anterior Crossbite (OAS p251)",
        "table": [
            ["Dento-alveolar", "Over-retained deciduous tooth", "Tongue blade, Catalan's appliance, double cantilever spring"],
            ["Functional", "Occlusal prematurity, pseudo Class III", "Eliminate prematurities"],
            ["Skeletal", "Jaw growth discrepancy", "Myofunctional or orthopaedic appliance"]
        ]
    },
    {
        "id": "comp_distalization",
        "title": "Extra-oral versus Intra-oral Distalization (OAS p261-263)",
        "table": [
            ["Extra-oral", "Head gear with face bow", "Intermittent, needs co-operation, prolonged treatment"],
            ["Intra-oral", "Sagittal, magnets, coil springs, pendulum", "Continuous effect; Nance button for anchorage"]
        ]
    },
    {
        "id": "comp_slow_rapid",
        "title": "Slow versus Rapid Expansion (OAS p274)",
        "table": [
            ["Slow", "0.5-1 mm per week; 2-4 pounds; 2-5 months", "Mostly dental, any age, lesser chance of relapse"],
            ["Rapid", "10-20 pounds; 1-2 weeks", "Skeletal, before fusion of the suture, more chance of relapse"]
        ]
    },
    {
        "id": "comp_coffin_quad",
        "title": "Coffin Spring versus Quad Helix (OAS p274-275)",
        "table": [
            ["Coffin spring", "Omega shaped 1.25 mm wire in acrylic", "Removable"],
            ["Quad helix", "0.038 inch wire with four helices", "Fixed to first molar bands; also rotates molars"]
        ]
    },
    {
        "id": "comp_first_second_premolar",
        "title": "First versus Second Premolar Extraction (OAS p283-284)",
        "table": [
            ["First premolar", "Moderate to severe crowding or proclination", "Greater posterior anchorage, more anterior retraction"],
            ["Second premolar", "Mild crowding, open bite", "4-5 mm anchorage loss desired, molars move forward"]
        ]
    },
    {
        "id": "comp_balancing_compensating",
        "title": "Balancing versus Compensating Extraction (OAS p286)",
        "table": [
            ["Balancing", "Opposite side, same arch", "Prevents midline shift"],
            ["Compensating", "Opposite jaw", "Preserves buccal occlusal relationship"]
        ]
    },
    {
        "id": "comp_removable_fixed",
        "title": "Removable versus Fixed Appliances (OAS p290-292)",
        "table": [
            ["Removable", "Only tipping; needs patient cooperation", "Easy hygiene, cheaper, less conspicuous"],
            ["Fixed", "All tooth movements, several at once", "Hygiene difficult: most important disadvantage"]
        ]
    },
    {
        "id": "comp_mechanical_myofunctional",
        "title": "Mechanical versus Myofunctional Appliances (OAS p289-290)",
        "table": [
            ["Mechanical", "Springs, elastics, screws", "Pre-determined direction of pressure"],
            ["Myofunctional", "Natural oro-facial muscle forces", "Loose fitting or passive; growth modification"]
        ]
    },
    {
        "id": "comp_adams_jackson",
        "title": "Adams versus Jackson's Clasp (OAS p298)",
        "table": [
            ["Adams", "Proximal undercuts, two arrowheads", "Partially or fully erupted teeth"],
            ["Jackson's (1906)", "Bucco-cervical and proximal undercuts", "Inadequate in partially erupted teeth"]
        ]
    },
    {
        "id": "comp_short_roberts_bow",
        "title": "Short Labial Bow versus Robert's Retractor (OAS p304-306)",
        "table": [
            ["Short labial bow", "0.7 mm, stiff", "Minor overjet; activate 1 mm"],
            ["Robert's retractor", "0.5 mm with 3 mm coil, flexible", "Severe proclination, overjet over 4 mm"]
        ]
    },
    {
        "id": "comp_supported_self_supported",
        "title": "Supported versus Self Supported Buccal Canine Retractor (OAS p312)",
        "table": [
            ["Supported", "0.5 mm wire in stainless steel tubing", "Up to 2 mm at a time"],
            ["Self supported", "0.7 mm wire", "Close helix 1 mm at a time"]
        ]
    },
    {
        "id": "comp_bite_planes",
        "title": "Anterior versus Posterior Bite Plane (OAS p317)",
        "table": [
            ["Anterior", "Behind the maxillary anteriors", "Deep bite: posteriors erupt"],
            ["Posterior", "Over the occlusal surfaces", "Crossbite: interference removed"]
        ]
    },
    {
        "id": "comp_banding_bonding",
        "title": "Banding versus Bonding (OAS p321-327)",
        "table": [
            ["Banding", "Posterior teeth, heavy forces", "Separation needed; caries under loose bands"],
            ["Bonding", "Esthetic, better hygiene", "Weaker; enamel loss and fracture risk"]
        ]
    },
    {
        "id": "comp_edgewise_ribbon",
        "title": "Edgewise versus Ribbon Arch Bracket (OAS p328)",
        "table": [
            ["Edgewise", "Horizontal labial slot, rectangular wire", "No tipping"],
            ["Ribbon arch", "Vertical slot, round wire", "Tipping; Begg appliance"]
        ]
    },
    {
        "id": "comp_class2_class3_elastics",
        "title": "Class II versus Class III Elastics (OAS p334)",
        "table": [
            ["Class II", "Lower molars to upper anteriors", "Lower molars move mesially"],
            ["Class III", "Upper molars to lower anteriors", "Upper buccal teeth move mesially"]
        ]
    },
    {
        "id": "comp_edgewise_begg",
        "title": "Edgewise versus Begg Technique (OAS p339-340)",
        "table": [
            ["Edgewise", "Heavy force, more friction", "Extraoral anchorage needed"],
            ["Begg", "Light differential force, minimal friction", "No extraoral force needed"]
        ]
    },
    {
        "id": "comp_order_bends",
        "title": "First, Second and Third Order Bends (OAS p339)",
        "table": [
            ["First order", "Bucco-lingual prominence", "Lateral inset, canine offset, molar offset"],
            ["Second order", "Mesio-distal inclination", "Tipback bends"],
            ["Third order", "Bucco-lingual root position", "Twist: torque"]
        ]
    },
    {
        "id": "comp_force_application_elimination",
        "title": "Force Application versus Force Elimination (OAS p348-349)",
        "table": [
            ["Force application", "Form changes first", "Function adapts"],
            ["Force elimination", "Function rehabilitated first", "Form changes"]
        ]
    },
    {
        "id": "comp_h_v_activator",
        "title": "H Activator versus V Activator (OAS p358)",
        "table": [
            ["H activator", "Marked advancement, minimal opening", "Horizontal growth pattern"],
            ["V activator", "3-5 mm advancement, 4-6 mm opening", "Vertical growth pattern"]
        ]
    },
    {
        "id": "comp_activator_bionator",
        "title": "Activator versus Bionator (OAS p357-375)",
        "table": [
            ["Activator", "Bulky; upper labial bow", "Andresen, 1908"],
            ["Bionator", "Less bulky, more elastic; palatal arch and vestibular wire", "Balters, early 1950's"]
        ]
    },
    {
        "id": "comp_fr2_fr3",
        "title": "FR 2 versus FR 3 (OAS p368-372)",
        "table": [
            ["FR 2", "Lower lip pads; upper labial bow", "Class II"],
            ["FR 3", "Upper lip pads; lower labial bow", "Class III, maxillary retrusion"]
        ]
    },
    {
        "id": "comp_herbst_jasper",
        "title": "Herbst versus Jasper Jumper (OAS p376-380)",
        "table": [
            ["Herbst", "Rigid tube and plunger", "Lower first premolar"],
            ["Jasper Jumper", "Flexible coil module", "Lower arch wire distal to the canine"]
        ]
    },
    {
        "id": "comp_orthodontic_orthopaedic_force",
        "title": "Orthodontic versus Orthopaedic Force (OAS p383)",
        "table": [
            ["Orthodontic", "50-100 grams", "Moves teeth"],
            ["Orthopaedic", "Over 400 grams", "Changes skeletal tissue"]
        ]
    },
    {
        "id": "comp_cervical_occipital",
        "title": "Cervical versus Occipital Head Gear (OAS p385-387)",
        "table": [
            ["Cervical", "Inferior and distal force", "Extrudes molars"],
            ["Occipital", "Superior and distal force", "Anchorage from the back of the head"]
        ]
    },
    {
        "id": "comp_headgear_facemask",
        "title": "Head Gear versus Face Mask (OAS p384-390)",
        "table": [
            ["Head gear", "Distal force", "Anchorage from neck or skull"],
            ["Face mask", "Forward force", "Anchorage from chin or forehead"]
        ]
    },
    {
        "id": "comp_chin_cup_types",
        "title": "Occipital versus Vertical Pull Chin Cup (OAS p393-394)",
        "table": [
            ["Occipital pull", "Occipital region", "Class III, mild to moderate prognathism"],
            ["Vertical pull", "Parietal region", "Steep mandibular plane, long anterior face"]
        ]
    },
    {
        "id": "comp_div1_div2_incisor_plan",
        "title": "Class II Division 1 versus Division 2 Incisor Plan (OAS p396-398)",
        "table": [
            [
                "Division 1",
                "Retroclination or bodily lingual movement",
                "Severe: growth modification or surgery"
            ],
            [
                "Division 2",
                "Palatal root torque",
                "Severe: procline to division 1 pattern first"
            ]
        ]
    },
    {
        "id": "comp_upper_lower_only_extraction",
        "title": "Upper-only versus Lower-only Extraction (OAS p399)",
        "table": [
            [
                "Upper only",
                "Class II cases",
                "Molar Class II, canine Class I"
            ],
            [
                "Lower only",
                "Class III cases",
                "Molar Class III, canine Class I"
            ]
        ]
    },
    {
        "id": "comp_spacing_crowding",
        "title": "Spacing versus Crowding (OAS p409-412)",
        "table": [
            [
                "Spacing",
                "Arch length exceeds tooth material",
                "Elastic chain or thread"
            ],
            [
                "Crowding",
                "Tooth material exceeds arch length",
                "Gain space, then align"
            ]
        ]
    },
    {
        "id": "comp_anterior_posterior_rotation",
        "title": "Anterior versus Posterior Rotation (OAS p412)",
        "table": [
            [
                "Anterior",
                "Occupies less space",
                "Derotation needs space"
            ],
            [
                "Posterior",
                "Occupies more space",
                "Derotation gains space"
            ]
        ]
    },
    {
        "id": "comp_class2_div1_div2_ch31",
        "title": "Class II Division 1 versus Division 2: Clinical Picture (OAS p415-423)",
        "table": [
            [
                "Division 1",
                "Proclined, convex profile",
                "Abnormal buccinator and mentalis activity"
            ],
            [
                "Division 2",
                "Retroclined centrals, straight profile",
                "No abnormal muscle activity"
            ]
        ]
    },
    {
        "id": "comp_camouflage_surgery",
        "title": "Camouflage versus Surgery in Class II (OAS p420-423)",
        "table": [
            [
                "Camouflage",
                "Mild to moderate, beyond growth",
                "Tooth movement into extraction space"
            ],
            [
                "Surgery",
                "Severe, after growth",
                "Maxillary set back or mandibular advancement"
            ]
        ]
    },
    {
        "id": "comp_true_pseudo_class3_ch32",
        "title": "True versus Pseudo Class III: Cause and Treatment (OAS p427-432)",
        "table": [
            [
                "True",
                "Skeletal, usually inherited",
                "Growth modulation, camouflage or surgery"
            ],
            [
                "Pseudo",
                "Occlusal prematurity, forward closure",
                "Remove the cause"
            ]
        ]
    },
    {
        "id": "comp_facemask_chincup_ch32",
        "title": "Face Mask versus Chin Cup in Class III (OAS p428-432)",
        "table": [
            [
                "Face mask",
                "Maxillary retrusion",
                "Protracts the maxilla"
            ],
            [
                "Chin cup",
                "Mandibular prognathism",
                "Used with high pull head gear"
            ]
        ]
    },
    {
        "id": "comp_skeletal_dental_openbite",
        "title": "Skeletal versus Dental Anterior Open Bite (OAS p435-436)",
        "table": [
            [
                "Skeletal",
                "Long narrow face, steep mandibular plane",
                "FR IV, vertical pull chin cup, surgery"
            ],
            [
                "Dental",
                "Proclined upper anteriors",
                "Habit breaker, box elastics"
            ]
        ]
    },
    {
        "id": "comp_anterior_posterior_openbite",
        "title": "Anterior versus Posterior Open Bite (OAS p433-440)",
        "table": [
            [
                "Anterior",
                "No vertical overlap of the anteriors",
                "Crib"
            ],
            [
                "Posterior",
                "No contact in centric occlusion",
                "Lateral tongue spikes"
            ]
        ]
    },
    {
        "id": "comp_skeletal_dental_crossbite",
        "title": "Skeletal versus Dental Crossbite (OAS p442-443)",
        "table": [
            [
                "Skeletal",
                "Jaw size discrepancy",
                "Usually inherited"
            ],
            [
                "Dental",
                "Tooth malposition",
                "Localized; eruption path, trauma, crowding"
            ]
        ]
    },
    {
        "id": "comp_coffin_quadhelix",
        "title": "Coffin Spring versus Quad Helix (OAS p448)",
        "table": [
            [
                "Coffin spring",
                "Omega wire, 1.25 mm",
                "Removable"
            ],
            [
                "Quad helix",
                "Four helices",
                "Expands molar and premolar region"
            ]
        ]
    },
    {
        "id": "comp_skeletal_dental_deepbite",
        "title": "Skeletal versus Dental Deep Bite (OAS p452)",
        "table": [
            [
                "Skeletal",
                "Upward forward mandibular rotation",
                "Reduced facial height and freeway space"
            ],
            [
                "Dental",
                "Anterior over-eruption or molar infra-occlusion",
                "Normal or large freeway space"
            ]
        ]
    },
    {
        "id": "comp_intrusion_extrusion",
        "title": "Intrusion versus Extrusion in Deep Bite (OAS p453-454)",
        "table": [
            [
                "Intrude anteriors",
                "Short lip, gummy smile",
                "Normal clearance"
            ],
            [
                "Extrude posteriors",
                "2-3 mm incisal exposure",
                "Increased clearance"
            ]
        ]
    },
    {
        "id": "comp_veau_davis",
        "title": "Veau versus Davis and Ritchie (OAS p459-460)",
        "table": [
            [
                "Davis and Ritchie, 1922",
                "Three groups",
                "Relative to the alveolar process"
            ],
            [
                "Veau, 1931",
                "Four groups",
                "From soft palate to complete bilateral"
            ]
        ]
    },
    {
        "id": "comp_early_late_lip",
        "title": "Early versus Late Lip Closure (OAS p464)",
        "table": [
            [
                "Early",
                "Within 45 days of birth",
                "Immunity to surgical shock"
            ],
            [
                "Late",
                "After completion of dentition",
                "More muscle mass"
            ]
        ]
    },
    {
        "id": "comp_corticotomy_pericision",
        "title": "Corticotomy versus Pericision (OAS p472)",
        "table": [
            [
                "Corticotomy",
                "Cuts interdental bone",
                "Hastens tooth movement"
            ],
            [
                "Pericision",
                "Cuts supra-crestal fibres",
                "Prevents relapse of rotations"
            ]
        ]
    },
    {
        "id": "comp_pre_post_surgical",
        "title": "Pre-Surgical versus Post-Surgical Orthodontics (OAS p474, p478)",
        "table": [
            [
                "Pre-surgical",
                "Alignment, co-ordination, decompensation",
                "Never more than one year"
            ],
            [
                "Post-surgical",
                "Occlusal detailing, root paralleling",
                "4-6 months"
            ]
        ]
    },
    {
        "id": "comp_principal_gingival",
        "title": "Principal versus Gingival Fibres (OAS p480)",
        "table": [
            [
                "Principal",
                "About 4 weeks",
                "4-5 months full-time retention"
            ],
            [
                "Supra-alveolar gingival",
                "As much as 40 weeks",
                "Further 7-8 months, reduced basis"
            ]
        ]
    },
    {
        "id": "comp_hawley_begg",
        "title": "Hawley's versus Begg Retainer (OAS p484-485)",
        "table": [
            [
                "Hawley's",
                "Short bow, canine to canine",
                "Cross-over wires"
            ],
            [
                "Begg",
                "Wire to the last erupted molar",
                "No cross-over wire"
            ]
        ]
    },
    {
        "id": "comp_soldering_welding",
        "title": "Soldering versus Welding (OAS p491-495)",
        "table": [
            [
                "Soldering",
                "Filler metal",
                "Torch, reducing flame"
            ],
            [
                "Welding",
                "No filler",
                "Heat and pressure, up to 1/10th of a second"
            ]
        ]
    },
    {
        "id": "comp_upper_lower_trim",
        "title": "Upper versus Lower Cast (OAS p499)",
        "table": [
            [
                "Upper",
                "Buccal 65, anterior 30 degrees",
                "Pointed front"
            ],
            [
                "Lower",
                "Buccal 60, posterior 115 degrees",
                "Curved front"
            ]
        ]
    },
    {
        "id": "comp_salt_pepper_mix",
        "title": "Salt and Pepper versus Single Mix (OAS p501-502)",
        "table": [
            [
                "Salt and pepper",
                "Alternate powder and monomer",
                "Porosity, uneven thickness"
            ],
            [
                "Single mix",
                "Mixed to a stringy stage",
                "Adapted with a moist finger"
            ]
        ]
    },
    {
        "id": "comp_klinefelter_turner",
        "title": "Klinefelter's versus Turner's Syndrome (OAS p506)",
        "table": [
            [
                "Klinefelter's",
                "Male",
                "Additional X chromosomes"
            ],
            [
                "Turner's",
                "Female",
                "One X chromosome missing"
            ]
        ]
    },
    {
        "id": "comp_mono_dizygotic",
        "title": "Monozygotic versus Dizygotic Twins (OAS p507-508)",
        "table": [
            [
                "Monozygotic",
                "One fertilized ovum",
                "Identical genes"
            ],
            [
                "Dizygotic",
                "Two ova, two sperms",
                "Like siblings"
            ]
        ]
    },
    {
        "id": "comp_hardware_software",
        "title": "Hardware versus Software (OAS p510)",
        "table": [
            [
                "Hardware",
                "Seen and touched",
                "Performs physical functions"
            ],
            [
                "Software",
                "Unseen instructions",
                "Makes the equipment work"
            ]
        ]
    },
    {
        "id": "comp_pordios_digigraph",
        "title": "PorDios versus Digi Graph (OAS p518)",
        "table": [
            [
                "PorDios",
                "Denmark",
                "X-ray digitized by digitizer, video or scanner"
            ],
            [
                "Digi Graph",
                "Dolphin, USA",
                "Sonic probe, no radiograph"
            ]
        ]
    },
    {
        "id": "comp_adult_child",
        "title": "Adult versus Child Patient (OAS p523)",
        "table": [
            [
                "Adult",
                "Tooth movement only",
                "Need is symptom related, detected by the patient"
            ],
            [
                "Child",
                "Tooth movement plus growth",
                "Need is based on signs detected by parents or practitioner"
            ]
        ]
    },
    {
        "id": "comp_adjunctive_comprehensive",
        "title": "Adjunctive versus Comprehensive Treatment (OAS p526-527)",
        "table": [
            [
                "Adjunctive",
                "Limited goals, short time",
                "Portion of the arch"
            ],
            [
                "Comprehensive",
                "More than six months",
                "Similar to treatment in adolescents"
            ]
        ]
    },
    {
        "id": "comp_services_prev_int_corr",
        "title": "Preventive versus Interceptive versus Corrective (OAS p21-22)",
        "table": [
            [
                "Preventive",
                "Before onset",
                "Preserve what is normal for that age"
            ],
            [
                "Interceptive",
                "Early stage",
                "Eliminate or reduce severity"
            ],
            [
                "Corrective",
                "Fully established",
                "Correct the malocclusion"
            ]
        ]
    },
    {
        "id": "comp_angle_case",
        "title": "Angle versus Case (OAS p23)",
        "table": [
            [
                "Angle",
                "Retain all teeth",
                "Arch expansion"
            ],
            [
                "Case",
                "Remove certain teeth",
                "Stability and facial esthetics"
            ]
        ]
    },
    {
        "id": "comp_longitudinal_cross",
        "title": "Longitudinal versus Cross-Sectional Studies (OAS p29)",
        "table": [
            [
                "Longitudinal",
                "Same sample, years or decades",
                "Expensive; sample may reduce"
            ],
            [
                "Cross sectional",
                "Different samples, short",
                "Large sample; repeatable"
            ]
        ]
    },
    {
        "id": "comp_endochondral_membranous",
        "title": "Endochondral versus Intra-Membranous Bone (OAS p33-34)",
        "table": [
            [
                "Endochondral",
                "Cartilaginous model",
                "Primary and secondary areolae"
            ],
            [
                "Intra-membranous",
                "Fibrous membrane",
                "Osteoid around collagen bundles"
            ]
        ]
    },
    {
        "id": "comp_periosteal_capsular",
        "title": "Periosteal versus Capsular Matrix (OAS p36)",
        "table": [
            [
                "Periosteal",
                "Direct, active",
                "Transformation by deposition and resorption"
            ],
            [
                "Capsular",
                "Indirect, passive",
                "Translation by capsule expansion"
            ]
        ]
    },
    {
        "id": "comp_synchondrosis_suture",
        "title": "Synchondrosis versus Suture (OAS p48-50)",
        "table": [
            [
                "Synchondrosis",
                "Primary cartilage",
                "Pressure adapted"
            ],
            [
                "Suture",
                "Bone at either side",
                "Tension adapted"
            ]
        ]
    },
    {
        "id": "comp_condyle_views",
        "title": "Two Views on the Condyle (OAS p54)",
        "table": [
            [
                "Earlier view",
                "Condylar cartilage pushes",
                "Primary growth"
            ],
            [
                "Present view",
                "Soft tissues carry the mandible away",
                "Secondary growth at the condyle"
            ]
        ]
    },
    {
        "id": "comp_maxilla_mandible_prenatal",
        "title": "Onset of Ossification: Palate versus Mandible (OAS p45-46)",
        "table": [
            [
                "Palate",
                "8th week",
                "Single centre derived from the maxilla"
            ],
            [
                "Mandible",
                "6th week",
                "One centre for each half"
            ]
        ]
    },
    {
        "id": "comp_terminal_planes",
        "title": "Terminal Planes (OAS p61-62)",
        "table": [
            [
                "Flush",
                "Same vertical plane",
                "End on, then Class I"
            ],
            [
                "Mesial step",
                "Lower more mesial",
                "Class I or Class III"
            ],
            [
                "Distal step",
                "Lower more distal",
                "Class II"
            ]
        ]
    },
    {
        "id": "comp_early_late_shift",
        "title": "Early versus Late Shift (OAS p61)",
        "table": [
            [
                "Early shift",
                "Primate space",
                "Early mixed dentition"
            ],
            [
                "Late shift",
                "Leeway space",
                "Late mixed dentition"
            ]
        ]
    },
    {
        "id": "comp_leeway_liability",
        "title": "Leeway Space versus Incisal Liability (OAS p62-66)",
        "table": [
            [
                "Leeway space",
                "Surplus",
                "1.8 mm upper, 3.4 mm lower"
            ],
            [
                "Incisal liability",
                "Shortage",
                "About 7 mm upper, 5 mm lower"
            ]
        ]
    },
    {
        "id": "comp_swallows",
        "title": "Infantile versus Mature Swallow (OAS p68)",
        "table": [
            [
                "Infantile",
                "Jaws apart",
                "Tongue between gum pads"
            ],
            [
                "Mature",
                "Teeth in occlusion",
                "Tongue within the arches"
            ]
        ]
    },
    {
        "id": "comp_maxillary_buttresses",
        "title": "Maxillary Buttresses (OAS p71-72)",
        "table": [
            [
                "Fronto-nasal",
                "Incisors, canines, first premolar",
                "Frontal bone"
            ],
            [
                "Malar-zygomatic",
                "Buccal teeth",
                "Three pathways"
            ],
            [
                "Pterygoid",
                "Second and third molars",
                "Base of the skull"
            ]
        ]
    },
    {
        "id": "comp_general_local",
        "title": "General versus Local Factors (OAS p99)",
        "table": [
            [
                "General",
                "Body as a whole",
                "Heredity, congenital, environment"
            ],
            [
                "Local",
                "One or more teeth",
                "Number, size, shape, frenum"
            ]
        ]
    },
    {
        "id": "comp_thyroid",
        "title": "Hypothyroidism versus Hyperthyroidism (OAS p112-113)",
        "table": [
            [
                "Hypothyroidism",
                "Late eruption",
                "Deciduous teeth over-retained"
            ],
            [
                "Hyperthyroidism",
                "Early eruption",
                "Osteoporosis"
            ]
        ]
    },
    {
        "id": "comp_extra_teeth",
        "title": "Supernumerary versus Supplemental (OAS p103-104)",
        "table": [
            [
                "Supernumerary",
                "Abnormal form",
                "Mesiodens"
            ],
            [
                "Supplemental",
                "Normal form",
                "Premolar and lateral incisor region"
            ]
        ]
    },
    {
        "id": "comp_tongue_thrust_types",
        "title": "Simple versus Complex Tongue Thrust (OAS p121)",
        "table": [
            [
                "Simple",
                "Teeth in contact",
                "Anterior open bite"
            ],
            [
                "Complex",
                "Teeth apart",
                "Open bite diffuse or absent"
            ]
        ]
    },
    {
        "id": "comp_mouth_breathers",
        "title": "Mouth Breathers (OAS p122)",
        "table": [
            [
                "Obstructive",
                "Nasal obstruction",
                "Polyps, adenoids"
            ],
            [
                "Habitual",
                "Unconscious",
                "Persists after removal"
            ],
            [
                "Anatomic",
                "Lip form",
                "Short upper lip"
            ]
        ]
    },
    {
        "id": "comp_habit_breakers",
        "title": "Habit Breakers (OAS p119)",
        "table": [
            [
                "Removable",
                "Clasps",
                "Passive appliance with crib"
            ],
            [
                "Fixed",
                "Molar bands",
                "Heavy gauge stainless steel wire"
            ]
        ]
    },
    {
        "id": "comp_hld_tpi",
        "title": "HLD Index versus TPI (OAS p128-130)",
        "table": [
            [
                "HLD index",
                "Draker, 1960",
                "13 and over: handicap"
            ],
            [
                "TPI",
                "Grainger, 1967",
                "Above 4.5: high"
            ]
        ]
    },
    {
        "id": "comp_weighted_indices",
        "title": "Weighted Indices (OAS p131-132)",
        "table": [
            [
                "Severity Estimate",
                "Grainger, 1960-61",
                "7 measurements"
            ],
            [
                "Occlusal Index",
                "Summers, 1966",
                "9 measurements"
            ],
            [
                "Priority Index",
                "Grainger, 1967",
                "11 measurements"
            ]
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
