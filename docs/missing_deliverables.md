# Missing Deliverables & Improvement Register

**Audit Scope:** Tasks 1–4 (`D:\ApexPlanet-Task-1` to `D:\ApexPlanet-Task-4`) + Task 5 Capstone Requirements  
**Status Legend:** `[Missing]` = Not present | `[Incomplete]` = Placeholder / partial | `[Cleanup]` = Duplicate or needs alignment

---

## 1. Missing Information Needed From User (Before Publishing / Linking)

| Item | Why Needed | Current Status |
| :--- | :--- | :--- |
| **GitHub Repository URLs (Tasks 1–4)** | Task 5 requires actual clickable links to all 4 previous repositories (no fabricated URLs). | `[Missing]` — Local `.git` folders exist, but URLs are not recorded in READMEs (`<your-repo-url>` placeholders). |
| **GitHub Username & Profile URL** | Needed for master repo URL (`Ganesh-Koli-Data-Analyst-Internship-Portfolio`), badges, and GitHub Pages URL. | `[Missing]` — Confirm exact GitHub username. |
| **Contact Details (Email / LinkedIn)** | Required for Master `README.md`, Portfolio Website Contact section, and LinkedIn post. | `[Missing]` — Not stored in existing task docs. |
| **Resume PDF (Optional for Day 5)** | Portfolio website has a "Download Resume" button; must remain unconfigured if no PDF is supplied. | `[Missing]` — Check if resume file should be linked or kept disabled/pending. |
| **Internship Timeline Dates** | Needed for the README Internship Journey Timeline table. | `[Partial]` — File timestamps show Task 1 (`Oct 2026`), Task 2 (`Oct 29, 2026`), Tasks 3–4 (`Dec 2, 2026`). Confirm official start/end dates or labels. |

---

## 2. Missing & Incomplete Deliverables Across Tasks 1–4

### A. Repository Hygiene & Standard Files
- `[Missing]` **`LICENSE` files** across all 4 tasks (`Task 1`–`Task 4`) and needed in `Task 5` master repository (recommended: MIT License).
- `[Missing]` **`.gitignore` and `requirements.txt`** in `Task 1` and `Task 2` (Task 1's `README.md` currently references a missing `requirements.txt`).
- `[Incomplete]` **Placeholder `git clone <your-repo-url>`** in `Task 3/README.md` and `Task 4/README.md`.

### B. Visual Evidence & Screenshots
- `[Missing]` **`Task 1/visualizations/` is empty** — charts exist inside `Data_Immersion_Wrangling.ipynb` only, not as standalone exported `.png` images.
- `[Missing]` **`Task 4/assets/screenshots/` is empty** — no screenshots of the Task 4 Streamlit viewer (`app.py`) or rendered PowerPoint slides (`Task_4_Final_Presentation.pptx`).
- `[Incomplete]` **`Task 3/assets/screenshots/`** contains 3 static generated preview PNGs (`01_executive_overview_preview.png`, `02_cohort_analysis_preview.png`, `03_rfm_segmentation_preview.png`) rather than live browser captures of the running Streamlit app.
- `[Missing]` **`Task 2/README.md`** does not embed figure previews inline (`![]()`).

### C. Documentation, Author Attribution & Cleanup
- `[Incomplete]` **`Task 1/README.md`** (39 lines) is overly minimal compared to Tasks 2–4 and lacks KPI summary, dataset metrics, and visual highlights.
- `[Cleanup]` **`Task 2/reports/LinkedIn_Video_Showcase_Script.md`** attributes authorship to `Data Analytics Intern / AI Pair Programmer` and cites an older 4-cluster RFM breakdown instead of Task 3's 6-tier RFM model.
- `[Cleanup]` **`Task 4/assets/charts/`** duplicates all 8 PNG charts already present in `Task 4/visualizations/`.
- `[Cleanup]` **`Task 3/data/raw/`** is empty while `ApexPlanet_DataAnalytics_Dataset (4).xlsx` sits in `Task 3/` root; same raw Excel file also sits in `Task 2/` root.
- `[Cleanup]` **Large HTML artifacts** in `Task 3/visualizations/` (`03_product_revenue.html` ~4.84 MB, `cohort_heatmap.html` ~4.85 MB) should remain in Task 3 or be linked rather than copied into the lightweight Master Portfolio repo.
- `[Incomplete]` **`Task 4/presentation/Task_4_Final_Presentation.pptx`** does not explicitly display **Ganesh Sanjay Koli** on Slide 1 / footer.

---

## 3. Task 5 Deliverables to Build (Days 2–8)

| Day | Deliverable | Status |
| :---: | :--- | :--- |
| **Day 1** | `project_audit.md`, `internship_overview.md`, `missing_deliverables.md`, `portfolio_roadmap.md`, `PROGRESS_TRACKER.md` | `[In Progress / Completing Today]` |
| **Day 2** | Master repository structure (`Ganesh-Koli-Data-Analyst-Internship-Portfolio`), initial `README.md`, `.gitignore`, `LICENSE` | `[Pending]` |
| **Day 3** | Polished, recruiter-ready Master `README.md` with badges, timeline, architecture, KPIs, previews, and verified repo links | `[Pending]` |
| **Day 4** | Unified 5-task directory integration (`Task-1` through `Task-5` summary folders, `assets/`, `docs/`, lightweight curated artifacts, refined presentation copy) | `[Pending]` |
| **Day 5** | Responsive GitHub Pages Portfolio Website (`index.html`, `style.css`, `script.js` + deployment guide) | `[Pending]` |
| **Day 6** | Final review & reflection (`learning_reflection.md`, `technical_skills.md`, `internship_journey.md`) + security/link/grammar audit | `[Pending]` |
| **Day 7** | Showcase assets (`linkedin_post.md`, `portfolio_video_script.md`, `video_recording_checklist.md`) | `[Pending]` |
| **Day 8** | Final testing (desktop/mobile website test, link validation, PPTX verification), `final_submission_checklist.md`, `portfolio_summary.md` | `[Pending]` |
