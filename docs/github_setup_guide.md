# GitHub Repository Setup & Deployment Guide

## 1. Repository Metadata

- **Repository Name:** `Ganesh-Koli-Data-Analyst-Internship-Portfolio`
- **Description:**
  > A complete Data Analytics Internship Portfolio showcasing five ApexPlanet internship tasks, including data cleaning, exploratory data analysis, SQL, business intelligence, interactive dashboards, statistical validation, and data storytelling.
- **Suggested GitHub Topics (14):**
  `data-analytics`, `data-analysis`, `python`, `pandas`, `numpy`, `sql`, `excel`, `power-bi`, `streamlit`, `data-visualization`, `business-intelligence`, `hypothesis-testing`, `data-storytelling`, `apexplanet-internship`

---

## 2. Adding Your Verified Repository & Contact Links

Before pushing publicly, update the marked configuration placeholders with your real URLs:
1. In `README.md` (GitHub Repository Links & Contact sections):
   - Replace `<TASK_1_REPO_URL>` through `<TASK_4_REPO_URL>` with your actual GitHub repo URLs (run `git remote -v` inside each task folder to verify).
   - Add your Email and LinkedIn URL in the Contact section.
2. In `script.js` (`PORTFOLIO_CONFIG` object):
   - Set `githubProfileUrl`, `taskRepoUrls` (Tasks 1–5), `email`, `linkedinUrl`, `dashboardUrl` (if hosted on Streamlit Community Cloud), and `resumePath` (once you add `assets/Ganesh_Koli_Resume.pdf`).

---

## 3. Pushing to GitHub (Manual Commands — Run Only After Your Review)

```bash
cd "D:\ApexPlanet-Task-5\Ganesh-Koli-Data-Analyst-Internship-Portfolio"
git init
git branch -M main
git add .
git commit -m "feat: initialize ApexPlanet Data Analyst Internship Master Portfolio"
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/Ganesh-Koli-Data-Analyst-Internship-Portfolio.git
git push -u origin main
```

---

## 4. Enabling GitHub Pages for the Portfolio Website

1. Open your repository on GitHub → **Settings** → **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Select Branch **`main`** and folder **`/ (root)`**, then click **Save**.
4. Wait 1–2 minutes for GitHub Actions to deploy; your site will be live at:
   `https://<YOUR_GITHUB_USERNAME>.github.io/Ganesh-Koli-Data-Analyst-Internship-Portfolio/`
