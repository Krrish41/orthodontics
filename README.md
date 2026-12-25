<p align="center"><img src="favicon.svg" width="88" alt="Orthodontics Pro icon"></p>

# Orthodontics Pro

**Year IV** in the [BDS Clinical Vault](https://krrish41.github.io/bds-vault/): Growth and development, Angle's classification, cephalometric analysis, anchorage and tooth movement, and removable, functional, and fixed appliances.

**[Open the website](https://krrish41.github.io/orthodontics/)**, **[download the notes as a PDF](https://krrish41.github.io/orthodontics/Orthodontics_Master_Notes.pdf)** or [read them as Markdown](Orthodontics_Master_Notes.md).

If these notes help you, please [star the BDS Clinical Vault repository](https://github.com/Krrish41/bds-vault). It helps students find it.

## What is inside

- **115 topics**, each written as a 15-mark university answer.
- Simple words, types, labelled diagrams, viva questions and flashcards, wherever the topic has them.
- A cheat sheet with the definitions, classifications and numbers that examiners ask for.
- **Voice Walk** reads the notes aloud. **Exam** gives you 25 minutes and marks part by part. **Spotters** hides the labels of a drawing.
- **Search and filters** on every page: by word, by section, or only what is new or was missed. British and American spelling both work.
- Your progress and your own notes are saved in your browser only. There is no account.
- Works on a phone, tablet or laptop, in dark or light mode. Every drawing has a version for both.

## Topics by section

| Section | Topics |
| :--- | ---: |
| Introduction | 2 |
| Growth and Development | 14 |
| Occlusion and Malocclusion | 14 |
| Diagnosis | 15 |
| Biomechanics | 9 |
| Preventive and Interceptive Orthodontics | 6 |
| Space Gaining | 8 |
| Orthodontic Appliances | 20 |
| Corrective Orthodontics | 13 |
| Surgical Orthodontics and Retention | 4 |
| Miscellaneous | 9 |
| Cheat sheet | 1 |

## How a 15-mark answer is marked here

| Part | Marks | What to write |
| :--- | ---: | :--- |
| Definitions & Terms | 2 | The textbook definition word for word. |
| Classifications With Authors | 3 | Every system named with its author, each class described. |
| Principles, Landmarks & Clinical Features | 4 | The mechanism, landmark, appliance part or clinical feature stated precisely, with numbers. |
| Comparison Tables | 3 | Differences set out in a table with matching rows. |
| Diagrams & Numbers | 3 | Labelled diagrams and exact values: angles, forces, distances and ages. |

## Books behind the notes

The code after a fact names the book and the page, so you can open it and check. Where two books differ, the notes give the answer to write first and still cite both.

| Code | Book | Authors | Page numbers |
| :--- | :--- | :--- | :--- |
| `OAS` | Orthodontics: The Art and Science, 3rd edition | SI Bhalajhi | Printed page = page shown minus 18. |

These are study notes, not clinical guidance. Check every drug dose in a current formulary before using it on a patient.

## The whole vault

| Year | Subject | Topics | Website | Notes (PDF) | Repository |
| :--- | :--- | ---: | :--- | :--- | :--- |
| III | **General Surgery Pro** | 24 | [Open](https://krrish41.github.io/general-surgery/) | [Download](https://krrish41.github.io/general-surgery/General_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/general-surgery) |
| III | **General Medicine Pro** | 21 | [Open](https://krrish41.github.io/General-Medicine/) | [Download](https://krrish41.github.io/General-Medicine/General_Medicine_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/General-Medicine) |
| III | **Oral Pathology Pro** | 21 | [Open](https://krrish41.github.io/Oral-Pathology/) | [Download](https://krrish41.github.io/Oral-Pathology/Oral_Pathology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/Oral-Pathology) |
| IV | **Prosthodontics Pro** | 266 | [Open](https://krrish41.github.io/prosthodontics/) | [Download](https://krrish41.github.io/prosthodontics/Prosthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/prosthodontics) |
| IV | **Oral and Maxillofacial Surgery Pro** | 480 | [Open](https://krrish41.github.io/oral-surgery/) | [Download](https://krrish41.github.io/oral-surgery/Oral_Surgery_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-surgery) |
| IV | **Periodontology Pro** | 308 | [Open](https://krrish41.github.io/periodontology/) | [Download](https://krrish41.github.io/periodontology/Periodontology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/periodontology) |
| IV | **Orthodontics Pro (this one)** | 115 | [Open](https://krrish41.github.io/orthodontics/) | [Download](https://krrish41.github.io/orthodontics/Orthodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/orthodontics) |
| IV | **Oral Medicine and Radiology Pro** | 971 | [Open](https://krrish41.github.io/oral-medicine-radiology/) | [Download](https://krrish41.github.io/oral-medicine-radiology/Oral_Medicine_and_Radiology_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/oral-medicine-radiology) |
| IV | **Pedodontics Pro** | 450 | [Open](https://krrish41.github.io/pedodontics/) | [Download](https://krrish41.github.io/pedodontics/Pedodontics_Master_Notes.pdf) | [GitHub](https://github.com/Krrish41/pedodontics) |

## For developers

The site is one static page built by a Python script. Nothing in `index.html` is edited by hand.

```text
content/                 the notes, as Python modules (edit these)
build_master_suite.py    builds the website, the Markdown and the PDF
portal-core/             shared design and engine, copied from the bds-vault repository
index.html, data/        the website; each topic loads when it is opened
topics.json              the topic list, also used by the hub
```

```bash
python build_master_suite.py                     # website, Markdown and PDF (needs Chrome or Edge)
VAULT_SKIP_PDF=1 python build_master_suite.py    # quick build without the PDF
python -m http.server                            # then open http://localhost:8000
```

Every push to `main` publishes the site through GitHub Pages.
