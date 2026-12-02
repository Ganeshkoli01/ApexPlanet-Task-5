/**
 * Portfolio Configuration & Interactive Controls
 * Update PORTFOLIO_CONFIG with your live GitHub, LinkedIn, Email, and Resume paths when ready.
 */
const PORTFOLIO_CONFIG = {
  resumePath: "", // Example once added: "./assets/Ganesh_Koli_Resume.pdf"
  githubMasterUrl: "https://github.com/Ganeshkoli01/ApexPlanet-Task-5",
  linkedinUrl: "",     // Example: "https://www.linkedin.com/in/<your-handle>/"
  email: "",           // Example: "ganeshkoli@example.com"
  taskRepoUrls: {
    task1: "",
    task2: "",
    task3: "",
    task4: "",
    task5: "https://github.com/Ganeshkoli01/ApexPlanet-Task-5",
  },
};

document.addEventListener("DOMContentLoaded", () => {
  initNavigation();
  initResumeButton();
  initDynamicLinks();
  initPreviewModal();
  initScrollReveal();
});

function initNavigation() {
  const toggle = document.getElementById("navToggle");
  const menu = document.getElementById("navMenu");
  if (!toggle || !menu) return;

  toggle.addEventListener("click", () => {
    const isOpen = menu.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(isOpen));
  });

  menu.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      menu.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
    });
  });
}

function initResumeButton() {
  const btn = document.getElementById("downloadResumeBtn");
  const note = document.getElementById("resumeNote");
  if (!btn || !note) return;

  if (PORTFOLIO_CONFIG.resumePath) {
    btn.setAttribute("data-resume-configured", "true");
    btn.title = "Download Resume PDF";
    btn.addEventListener("click", () => {
      const link = document.createElement("a");
      link.href = PORTFOLIO_CONFIG.resumePath;
      link.download = "Ganesh_Sanjay_Koli_Resume.pdf";
      link.click();
    });
  } else {
    btn.addEventListener("click", () => {
      note.textContent =
        "Resume PDF is not attached yet. Add your PDF and set PORTFOLIO_CONFIG.resumePath in script.js to enable download.";
    });
  }
}

function initDynamicLinks() {
  // Upgrade task links only when real GitHub URLs are provided in PORTFOLIO_CONFIG
  document.querySelectorAll("[data-task-repo]").forEach((anchor) => {
    const key = anchor.getAttribute("data-task-repo");
    const customUrl = PORTFOLIO_CONFIG.taskRepoUrls[key];
    if (customUrl) {
      anchor.href = customUrl;
      anchor.target = "_blank";
      anchor.rel = "noopener noreferrer";
    }
  });

  const githubLink = document.getElementById("githubLink");
  if (githubLink && PORTFOLIO_CONFIG.githubMasterUrl) {
    githubLink.href = PORTFOLIO_CONFIG.githubMasterUrl;
    githubLink.target = "_blank";
    githubLink.rel = "noopener noreferrer";
  }

  const linkedinEl = document.getElementById("linkedinPlaceholder");
  if (linkedinEl && PORTFOLIO_CONFIG.linkedinUrl) {
    const a = document.createElement("a");
    a.href = PORTFOLIO_CONFIG.linkedinUrl;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    a.className = "contact-pill";
    a.textContent = "LinkedIn Profile";
    linkedinEl.replaceWith(a);
  }

  const emailEl = document.getElementById("emailPlaceholder");
  if (emailEl && PORTFOLIO_CONFIG.email) {
    const a = document.createElement("a");
    a.href = `mailto:${PORTFOLIO_CONFIG.email}`;
    a.className = "contact-pill";
    a.textContent = PORTFOLIO_CONFIG.email;
    emailEl.replaceWith(a);
  }
}

function initPreviewModal() {
  const modal = document.getElementById("previewModal");
  const modalImg = document.getElementById("modalImg");
  const modalTitle = document.getElementById("modalTitle");
  const closeBtn = document.getElementById("modalClose");
  const backdrop = document.getElementById("modalBackdrop");
  if (!modal || !modalImg || !modalTitle) return;

  const close = () => {
    modal.hidden = true;
    modalImg.src = "";
  };

  document.querySelectorAll(".preview-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      modalImg.src = btn.getAttribute("data-preview-img") || "";
      modalTitle.textContent = btn.getAttribute("data-preview-title") || "Project Preview";
      modal.hidden = false;
    });
  });

  if (closeBtn) closeBtn.addEventListener("click", close);
  if (backdrop) backdrop.addEventListener("click", close);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !modal.hidden) close();
  });
}

function initScrollReveal() {
  const items = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.08 }
  );

  items.forEach((el) => observer.observe(el));
}
