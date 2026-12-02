<div align="center">

# 🎓 AlgoProfessor Examination Reform Policy 2026

### A skill-first, 100-mark framework that replaces the written end-semester exam

*Assess students on what they can **build, defend and ship**, not on what they can memorise.*

[![Live site](https://img.shields.io/badge/Live_site-Interactive_policy-1F3864?style=for-the-badge&logo=githubpages&logoColor=white)](https://drssnaiml1-cell.github.io/algoprofessor-exam-reform-policy/)
[![Policy PDF](https://img.shields.io/badge/Policy-One--page_PDF-B8860B?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](AlgoProfessor_Exam_Reform_Policy_2026.pdf)
[![Contact](https://img.shields.io/badge/Implement_it-ceo%40algoprofessor.com-1F3864?style=for-the-badge&logo=maildotru&logoColor=white)](mailto:ceo@algoprofessor.com)

![NEP 2020](https://img.shields.io/badge/Aligned-NEP_2020-B8860B)
![NBA/NAAC](https://img.shields.io/badge/OBE-NBA%20%7C%20NAAC-1F3864)
![LaTeX](https://img.shields.io/badge/Typeset_in-LaTeX-008080?logo=latex&logoColor=white)
[![Build PDF](https://github.com/drssnaiml1-cell/algoprofessor-exam-reform-policy/actions/workflows/build-pdf.yml/badge.svg)](https://github.com/drssnaiml1-cell/algoprofessor-exam-reform-policy/actions/workflows/build-pdf.yml)

</div>

---

## 🌐 Interactive page

**👉 [drssnaiml1-cell.github.io/algoprofessor-exam-reform-policy](https://drssnaiml1-cell.github.io/algoprofessor-exam-reform-policy/)**

The live page has:

- 🍩 a clickable **marks donut chart**: click a component to see what is assessed and where it comes from
- 🧮 a **student score calculator**: move sliders to see the total, UGC grade and pass status
- 🏆 a **Kaggle leaderboard band calculator**
- 📄 the embedded one-page policy PDF, plus a contact button for universities

---

## 📊 How the 100 marks are split

```mermaid
pie showData
    title 100-Mark Skill-First Framework
    "A. Skill Mastery Labs" : 25
    "B. Kaggle & Open Competitions" : 15
    "C. Industry Skill Evaluation" : 10
    "D. Hackathon & Product Development" : 50
```

| Component | Assessment element | Marks | Adapted from |
|---|---|:---:|---|
| **A. Skill Mastery Labs** | Weekly skill problem sets, auto-graded with hidden tests | 8 | Harvard CS50 problem sets |
| | Competency checkpoints, mastery-based, re-attempt allowed | 7 | Olin College competency assessment |
| | Live coding & debugging practical (open tools) | 5 | Industry technical interview |
| | Code-explain viva: defend your own code | 5 | Oxford / Cambridge tutorial viva |
| **B. Kaggle & Open Competitions** | Valid submissions in ≥ 2 approved competitions | 5 | Kaggle / Zindi / AIcrowd |
| | Leaderboard percentile band | 5 | Private leaderboard |
| | Public notebook / technical write-up | 5 | Open-science peer review |
| **C. Industry Skill Evaluation** | Live industry problem or mini-internship, rated by employer | 6 | University of Waterloo co-op evaluation |
| | Reflective learning log & skill self-assessment | 4 | Waterloo Future Ready Talent Framework |
| **D. Hackathon & Product Development** | Proposal & mid-semester milestone report | 5 | Stanford CS229 / CS230 projects |
| | Problem framing & user validation | 5 | Olin Collaborative Design; MIT 2.009 |
| | Working prototype / MVP: live demo | 15 | MIT 2.009 alpha prototype |
| | Engineering quality: tests, CI, deployment, README | 8 | CS50 final project + DevOps practice |
| | Responsible-AI review: bias, privacy, safety, model card | 5 | Model cards; NIST AI RMF |
| | Product-launch pitch & product sheet to industry jury | 5 | MIT 2.009 Prototype Launch |
| | Individual oral defence on the team project | 7 | Aalborg University PBL exam |
| | **Grand total** | **100** | Replaces the written exam |

> Universities are named as sources of inspiration only. None is affiliated with or endorses this policy.

---

## 🔁 How a semester runs

```mermaid
flowchart LR
    A["🧪 Weekly skill labs<br/>& checkpoints"] --> B["🏆 Kaggle<br/>competitions"]
    B --> C["🏭 Industry<br/>problem"]
    C --> D["📝 Proposal &<br/>milestone"]
    D --> E["⚡ 24-hour<br/>hackathon end-exam"]
    E --> F["🎤 Launch pitch &<br/>individual oral defence"]
    F --> G["🎓 Grade<br/>(UGC 10-point)"]
    style E fill:#B8860B,color:#fff,stroke:#1F3864
    style G fill:#1F3864,color:#fff,stroke:#B8860B
```

---

## 📜 Operating rules

1. **Hackathon end-exam:** 24 hours on campus; teams of 3–4; problems released at the start; jury of faculty, one external examiner and one industry expert; individual marks from the oral defence and Git contribution logs.
2. **Competitions:** the department approves the list at semester start; own work only, with forked notebooks credited.
3. **Leaderboard band (5 marks):** Top 10% = 5 · Top 25% = 4 · Top 50% = 3 · valid submission = 1.
4. **Mastery re-attempts:** a failed competency checkpoint may be re-attempted once; the higher score counts.
5. **Research fast-track:** a project paper accepted at a Scopus-indexed venue earns the full 5 marks for the milestone element.
6. **Passing & grading:** at least 40/100 overall and 20/50 in Component D; UGC 10-point scale: O ≥ 90 · A+ 80–89 · A 70–79 · B+ 60–69 · B 55–59 · C 50–54 · P 40–49 · F < 40.
7. **AI-tool use:** allowed only with a disclosure log of tools, prompts and where output was used; undisclosed use or copied code scores zero for that element.
8. **Inclusion:** extra time and assistive tools for documented needs; free GPU/cloud credits for every student.

---

## 📁 Repository contents

| File | Description |
|---|---|
| [`AlgoProfessor_Exam_Reform_Policy_2026.tex`](AlgoProfessor_Exam_Reform_Policy_2026.tex) | LaTeX source of the one-page policy |
| [`AlgoProfessor_Exam_Reform_Policy_2026.pdf`](AlgoProfessor_Exam_Reform_Policy_2026.pdf) | Compiled one-page A4 PDF |
| [`index.html`](index.html) | Interactive GitHub Pages site (no external dependencies) |
| [`.github/workflows/build-pdf.yml`](.github/workflows/build-pdf.yml) | Recompiles the PDF on every change to the `.tex` file |

### Build the PDF locally

```bash
pdflatex AlgoProfessor_Exam_Reform_Policy_2026.tex
```

### Colour palette

| Name | Hex | Use |
|---|---|---|
| `APNavy` | `#1F3864` | Primary navy |
| `APGold` | `#B8860B` | Gold accent |
| `APCream` | `#F3ECD9` | Component cells |
| `APMist` | `#E4E9F2` | Sub-total rows |
| `APGrey` | `#444444` | Meta text |

---

## 🤝 Implement this framework at your university

Universities and colleges that want to **adopt it, pilot it in one department, or adapt it to their regulations**, please write to:

### 📩 [ceo@algoprofessor.com](mailto:ceo@algoprofessor.com?subject=Implementing%20the%20AlgoProfessor%20Examination%20Reform%20Policy)

---

<div align="center">

**Dr S Satyanarayana** Ph.D., PDF(AI), FARSC
Founder, CEO & Chief Agentic AI Scientist, AlgoProfessor
[www.algoprofessor.com](https://www.algoprofessor.com) · Policy Ref AP/EXR/2026/02 · Effective Academic Year 2027–28

</div>
