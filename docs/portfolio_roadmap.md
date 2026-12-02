# 8-Day Portfolio Integration Roadmap — ApexPlanet Task 5

**Target Master Repository:** `Ganesh-Koli-Data-Analyst-Internship-Portfolio`  
**Workspace:** `D:\ApexPlanet-Task-5`  
**Rule:** Execute Day 1 through Day 8 in sequence without skipping any day. Do not overwrite or delete existing Task 1–4 repositories, and ask for user permission before pushing to GitHub or deploying publicly.

---

## Architecture: How Tasks 1–4 Connect Into Task 5

```text
[Task 1: Data Immersion & Wrangling]
   Raw Excel (1,000 rows) -> Validated CSV (1,000 × 18) + Quality & Outlier Audits
        │
        ▼
[Task 2: EDA & Business Intelligence]
   3NF SQLite Warehouse (apexplanet_bi.db) + 7 SQL Business Queries + 12 EDA Figures + Mockup
        │
        ▼
[Task 3: Deep-Dive & Interactive Dashboard]
   Canonical Cleaning ("Unknown" City, 1,000 Order_IDs) -> 5 KPIs, Cohorts, RFM/K-Means -> 7-Page Streamlit App
        │
        ▼
[Task 4: Storytelling & Statistical Validation]
   Cross-Task Reconciliation -> 11 Hypothesis Tests, 95% CIs, Power & A/B Plan -> 18-Slide Executive PPTX
        │
        ▼
[Task 5: Master Portfolio Integration]
   Ganesh-Koli-Data-Analyst-Internship-Portfolio/
   ├── README.md (Homepage + Timeline + KPIs + Visuals + Links to Tasks 1–4)
   ├── LICENSE & .gitignore
   ├── Task-1-Data-Immersion-Wrangling/          (Curated summary, link to Task 1 repo, reports)
   ├── Task-2-EDA-Business-Intelligence/         (Curated summary, SQL showcase, link to Task 2 repo)
   ├── Task-3-Deep-Dive-Dashboard/               (Curated summary, architecture, link to Task 3 repo)
   ├── Task-4-Data-Storytelling-Statistics/      (Curated summary, statistical tables, link to Task 4 repo)
   ├── Task-5-Capstone-Portfolio/                (Portfolio summary, skills, reflection, refined PPTX)
   ├── assets/                                   (Curated charts & live app/slide screenshots)
   ├── docs/                                     (Audit, overview, roadmap, journey, reflection, checklists)
   └── portfolio-website/ (or root /docs)        (index.html, style.css, script.js for GitHub Pages)
```

> **Lightweight Repo Principle:** Instead of duplicating raw/large datasets or 4.8 MB interactive HTML files from Tasks 1–4, each `Task-N-.../` folder in the master repository provides a crisp task `README.md`, lightweight highlights/artifacts, and direct links to the dedicated Task 1–4 GitHub repositories (once URLs are confirmed by the user).

---

## Day-by-Day Execution Plan

### Day 1 — Complete Project Audit & Planning *(Current)*
- Inspect `D:\ApexPlanet-Task-1` through `D:\ApexPlanet-Task-5`.
- Catalog existing notebooks, scripts, SQL schemas, dashboards, presentations, screenshots, and `.git` repos.
- Document cross-task methodological differences and missing deliverables.
- **Outputs:** `project_audit.md`, `internship_overview.md`, `missing_deliverables.md`, `portfolio_roadmap.md`, `PROGRESS_TRACKER.md`.

### Day 2 — Master GitHub Repository Setup & Skeleton
- Confirm actual GitHub repo URLs (Tasks 1–4), GitHub username, contact links, and internship dates with user.
- Create `Ganesh-Koli-Data-Analyst-Internship-Portfolio` folder structure in `D:\ApexPlanet-Task-5` (keeping workspace clean and modular).
- Create `.gitignore`, `LICENSE` (MIT), and initial `README.md` skeleton + GitHub topics list.
- **Outputs:** Initialized repo layout, `.gitignore`, `LICENSE`, foundational `README.md`.

### Day 3 — Professional Master `README.md` Development
- Build the recruiter-facing homepage `README.md` featuring:
  - Title, badges, profile & ApexPlanet internship overview
  - Internship journey timeline table
  - End-to-end 5-task summary table & architecture diagram
  - Verified North Star KPIs & statistical highlights
  - Technologies, tools & libraries matrix
  - Dashboard & PowerPoint presentation previews
  - Actual GitHub repository links, contact details & acknowledgements
- **Outputs:** Publication-ready `README.md`.

### Day 4 — Integrate All Five Tasks Cleanly
- Populate `Task-1-Data-Immersion-Wrangling/` through `Task-5-Capstone-Portfolio/` with task-specific `README.md` files and lightweight curated reports/scripts/charts (linking rather than duplicating heavy datasets).
- Curate `assets/screenshots/` and `assets/project_images/` (including capturing real screenshots of Task 3 & Task 4 Streamlit dashboards and Task 4 PPTX slides if runnable locally).
- Add Ganesh Sanjay Koli's attribution to a copied/refined presentation in `Task-5-Capstone-Portfolio/final_presentation/` without modifying original Task 4 files unless approved.
- **Outputs:** Unified 5-task directory structure, `assets/`, `docs/`.

### Day 5 — Optional Professional Portfolio Website (GitHub Pages)
- Build a responsive, modern static portfolio website (`index.html`, `style.css`, `script.js`):
  - Sections: Home, About Me, Skills, Internship Experience, 5 Task Project Cards, Technical Tools, Learning Journey, Contact.
  - Keep "Download Resume" clearly unconfigured/placeholder until user provides a resume PDF, and use only verified repo/demo links.
- Write step-by-step GitHub Pages deployment instructions.
- **Outputs:** `index.html`, `style.css`, `script.js`, GitHub Pages guide.

### Day 6 — Final Review & Professional Reflection
- Audit all 5 task descriptions, links, spelling/grammar, formatting, and confirm zero credentials, API keys, or private data exist.
- Author genuine, non-exaggerated reflection documents covering skills, challenges, SQL/BI/statistical learnings, and future goals.
- **Outputs:** `learning_reflection.md`, `technical_skills.md`, `internship_journey.md`.

### Day 7 — LinkedIn Completion Post & Portfolio Walkthrough Video
- Draft a genuine LinkedIn post highlighting the 5 tasks, tech stack, and verified learnings (without claiming unissued certificates).
- Write a structured 3–5 minute walkthrough video script (`0:00`–`5:00`), screen-recording sequence, speaking points, video title, and LinkedIn video description.
- **Outputs:** `linkedin_post.md`, `portfolio_video_script.md`, `video_recording_checklist.md`.

### Day 8 — Final Testing, Verification & Submission Sign-Off
- Validate all markdown & website links, inspect `Task_4_Final_Presentation.pptx` / refined deck, test the portfolio website across desktop and mobile viewports in a real browser.
- Produce final submission checklist and portfolio summary; guide user through GitHub push & Pages deployment upon explicit approval.
- **Outputs:** `final_submission_checklist.md`, `portfolio_summary.md`, updated `PROGRESS_TRACKER.md`.
