<div align="center">

<a href="https://www.algoprofessor.com"><img src="assets/algoprofessor-logo.png" alt="AlgoProfessor" width="220"></a>

# 🎓 AlgoProfessor Examination Reform Policy 2026

### A skill-first, 100-mark framework that replaces the written end-semester exam

*Assess students on what they can **build, defend and ship**, not on what they can memorise.*

[![Live site](https://img.shields.io/badge/Live_site-Interactive_policy-000080?style=for-the-badge&logo=githubpages&logoColor=white)](https://drssnaiml1-cell.github.io/algoprofessor-exam-reform-policy/)
[![Policy PDF](https://img.shields.io/badge/Policy-One--page_PDF-FF9933?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](AlgoProfessor_Exam_Reform_Policy_2026.pdf)
[![Contact](https://img.shields.io/badge/Implement_it-ceo%40algoprofessor.com-138808?style=for-the-badge&logo=maildotru&logoColor=white)](mailto:ceo@algoprofessor.com)

![NEP 2020](https://img.shields.io/badge/Aligned-NEP_2020-FF9933)
![NBA/NAAC](https://img.shields.io/badge/OBE-NBA%20%7C%20NAAC-000080)
![LaTeX](https://img.shields.io/badge/Typeset_in-LaTeX-138808?logo=latex&logoColor=white)
[![Build PDF](https://github.com/drssnaiml1-cell/algoprofessor-exam-reform-policy/actions/workflows/build-pdf.yml/badge.svg)](https://github.com/drssnaiml1-cell/algoprofessor-exam-reform-policy/actions/workflows/build-pdf.yml)

</div>

---

## 🌐 Interactive page

**👉 [drssnaiml1-cell.github.io/algoprofessor-exam-reform-policy](https://drssnaiml1-cell.github.io/algoprofessor-exam-reform-policy/)**

The live page has:

Styled only in the Indian flag colours: saffron `#FF9933`, white `#FFFFFF`, India green `#138808` and navy `#000080`.

- 🍩 an animated **marks donut chart** with tabs: click a component to see each element, its marks and where it comes from
- 🧮 a **student score calculator** with profiles (Topper, Average, Borderline, Strong labs/weak hackathon), a live score ring, UGC grade and pass status
- 🏆 a **Kaggle leaderboard band calculator**
- 🔁 a semester timeline, expandable rules and flip cards for each university benchmark
- 📄 the embedded one-page policy PDF, plus a contact button for universities

---

## 📊 How the 100 marks are split

```mermaid
%%{init: {"theme":"base","themeVariables":{"pie1":"#138808","pie2":"#FF9933","pie3":"#FFFFFF","pie4":"#000080","pieStrokeColor":"#000080","pieStrokeWidth":"2px","pieOuterStrokeColor":"#000080","pieOuterStrokeWidth":"3px","pieTitleTextColor":"#000080","pieSectionTextColor":"#000080","pieLegendTextColor":"#000080","pieOpacity":"1"}}}%%
pie showData
    title 100-Mark Skill-First Framework
    "D. Hackathon & Product Development" : 50
    "A. Skill Mastery Labs" : 25
    "B. Kaggle & Open Competitions" : 15
    "C. Industry Skill Evaluation" : 10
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
%%{init: {"theme":"base","themeVariables":{"lineColor":"#000080","primaryTextColor":"#000080","fontFamily":"Times New Roman"}}}%%
flowchart LR
    A["🧪 Weekly skill labs<br/>& checkpoints"] --> B["🏆 Kaggle<br/>competitions"]
    B --> C["🏭 Industry<br/>problem"]
    C --> D["📝 Proposal &<br/>milestone"]
    D --> E["⚡ 24-hour<br/>hackathon end-exam"]
    E --> F["🎤 Launch pitch &<br/>individual oral defence"]
    F --> G["🎓 Grade<br/>(UGC 10-point)"]
    classDef saffron fill:#FF9933,stroke:#000080,stroke-width:2px,color:#000080
    classDef white fill:#FFFFFF,stroke:#000080,stroke-width:2px,color:#000080
    classDef green fill:#138808,stroke:#000080,stroke-width:2px,color:#FFFFFF
    classDef navy fill:#000080,stroke:#FF9933,stroke-width:3px,color:#FFFFFF
    class A,D saffron
    class B,F white
    class C green
    class E navy
    class G green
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
| [`assets/`](assets) | AlgoProfessor logo and icon |
| [`index.html`](index.html) | Interactive GitHub Pages site (no external dependencies) |
| [`.github/workflows/build-pdf.yml`](.github/workflows/build-pdf.yml) | Recompiles the PDF on every change to the `.tex` file |

### Build the PDF locally

```bash
pdflatex AlgoProfessor_Exam_Reform_Policy_2026.tex
```

### Colour palette

**Website and README (Indian flag colours only)**

| Colour | Hex | Use |
|---|---|---|
| Saffron | `#FF9933` | Accents, buttons, Component A |
| White | `#FFFFFF` | Background, Component B |
| India green | `#138808` | Pass status, Component D |
| Navy (Ashoka chakra) | `#000080` | Text, borders, Component C |

**Printed policy PDF:** navy `#1F3864` and gold `#B8860B` (defined at the top of the `.tex` file).

---|---|---|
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

<img src="assets/algoprofessor-icon.png" alt="AlgoProfessor" width="56">

**Dr S Satyanarayana** Ph.D., PDF(AI), FARSC
Founder, CEO & Chief Agentic AI Scientist, AlgoProfessor
[www.algoprofessor.com](https://www.algoprofessor.com) · Policy Ref AP/EXR/2026/02 · Effective Academic Year 2027–28

</div>
