/* ========================================
   PORTFOLIO - MAIN JAVASCRIPT
   ======================================== */

document.addEventListener('DOMContentLoaded', function () {

  /* ─── Loader ─────────────────────── */
  const loader = document.getElementById('loader-overlay');
  if (loader) {
    window.addEventListener('load', () => {
      setTimeout(() => loader.classList.add('hidden'), 800);
    });
  }

  /* ─── Navbar ─────────────────────── */
  const navbar = document.querySelector('.navbar');
  const hamburger = document.getElementById('hamburger');
  const navLinks = document.getElementById('navLinks');

  window.addEventListener('scroll', () => {
    if (window.scrollY > 50) navbar?.classList.add('scrolled');
    else navbar?.classList.remove('scrolled');
    updateActiveNav();
    toggleScrollTop();
  });

  hamburger?.addEventListener('click', () => {
    navLinks?.classList.toggle('open');
    const spans = hamburger.querySelectorAll('span');
    hamburger.classList.toggle('open');
  });

  // Close mobile nav on link click
  document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => navLinks?.classList.remove('open'));
  });

  /* ─── Active Nav on Scroll ──────── */
  function updateActiveNav() {
    const sections = document.querySelectorAll('section[id]');
    let current = '';
    sections.forEach(s => {
      const top = s.offsetTop - 100;
      if (window.scrollY >= top) current = s.getAttribute('id');
    });
    document.querySelectorAll('.nav-link').forEach(link => {
      link.classList.remove('active');
      if (link.getAttribute('href') === '#' + current) link.classList.add('active');
    });
  }

  /* ─── Dark Mode ─────────────────── */
  const darkToggle = document.getElementById('darkModeToggle');
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme === 'dark') {
    document.body.classList.add('dark-mode');
    if (darkToggle) darkToggle.innerHTML = '<i class="fas fa-sun"></i>';
  }

  darkToggle?.addEventListener('click', () => {
    document.body.classList.toggle('dark-mode');
    const isDark = document.body.classList.contains('dark-mode');
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
    darkToggle.innerHTML = isDark
      ? '<i class="fas fa-sun"></i>'
      : '<i class="fas fa-moon"></i>';
  });

  /* ─── Typing Effect ─────────────── */
  const typingEl = document.getElementById('typingText');
  const typingTexts = window.TYPING_TEXTS || ['Developer', 'Designer'];
  let tIdx = 0, cIdx = 0, isDeleting = false;

  function typeLoop() {
    const current = typingTexts[tIdx];
    if (isDeleting) {
      typingEl.textContent = current.substring(0, cIdx - 1);
      cIdx--;
    } else {
      typingEl.textContent = current.substring(0, cIdx + 1);
      cIdx++;
    }
    if (!isDeleting && cIdx === current.length) {
      setTimeout(() => { isDeleting = true; }, 1800);
    } else if (isDeleting && cIdx === 0) {
      isDeleting = false;
      tIdx = (tIdx + 1) % typingTexts.length;
    }
    const speed = isDeleting ? 60 : 100;
    setTimeout(typeLoop, speed);
  }
  if (typingEl) typeLoop();

  /* ─── Scroll Animations ─────────── */
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        // Trigger skill bars
        const bars = e.target.querySelectorAll('.skill-bar-fill');
        bars.forEach(bar => {
          bar.style.width = bar.dataset.width + '%';
        });
      }
    });
  }, { threshold: 0.1 });

  document.querySelectorAll('.fade-up').forEach(el => observer.observe(el));

  /* ─── Skill Bars ─────────────────── */
  const skillObserver = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.querySelectorAll('.skill-bar-fill').forEach(bar => {
          setTimeout(() => { bar.style.width = bar.dataset.width + '%'; }, 200);
        });
        skillObserver.unobserve(e.target);
      }
    });
  }, { threshold: 0.3 });

  const skillsSection = document.getElementById('about');
  if (skillsSection) skillObserver.observe(skillsSection);

  /* ─── About Tabs ─────────────────── */
  /* ─── About Tabs ─────────────────── */
const aboutTabs = document.querySelectorAll('.about-tab');
const tabPanes = document.querySelectorAll('.tab-pane');

if (aboutTabs.length > 0) {
  aboutTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      aboutTabs.forEach(t => t.classList.remove('active'));
      tabPanes.forEach(p => p.classList.remove('active'));

      tab.classList.add('active');

      const target = document.getElementById(tab.dataset.tab);
      if (target) {
        target.classList.add('active');
      }
    });
  });
}
  /* ─── Project Filter & Search ────── */
  const filterBtns = document.querySelectorAll('.filter-btn');
  const searchInput = document.getElementById('projectSearch');
  const projectsGrid = document.getElementById('projectsGrid');

  function loadProjects(category = 'all', search = '') {
    if (!projectsGrid) return;
    const params = new URLSearchParams({ category, search });
    fetch('/api/projects/?' + params)
      .then(r => r.json())
      .then(data => {
        projectsGrid.innerHTML = '';
        if (data.projects.length === 0) {
          projectsGrid.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:var(--text-muted);padding:40px">No projects found.</div>';
          return;
        }
        data.projects.forEach((p, i) => {
          projectsGrid.insertAdjacentHTML('beforeend', buildProjectCard(p, i));
        });
        // Animate new cards
        setTimeout(() => {
          projectsGrid.querySelectorAll('.project-card').forEach(c => c.classList.add('in'));
        }, 50);
      })
      .catch(() => {});
  }

  function buildProjectCard(p, i) {
    const imgHTML = p.image
      ? `<img src="${p.image}" alt="${p.title}" loading="lazy">`
      : `<div class="proj-placeholder"><i class="fas fa-code"></i></div>`;
    const techHTML = p.technologies.map(t => `<span class="tech-tag">${t}</span>`).join('');
    const ghBtn = p.github_url ? `<a href="${p.github_url}" target="_blank" class="overlay-btn" title="GitHub"><i class="fab fa-github"></i></a>` : '';
    const liveBtn = p.live_url ? `<a href="${p.live_url}" target="_blank" class="overlay-btn" title="Live Demo"><i class="fas fa-external-link-alt"></i></a>` : '';
    return `
      <div class="project-card fade-up" style="transition-delay:${i * 0.05}s">
        <div class="project-img">
          ${imgHTML}
          <div class="project-overlay">${ghBtn}${liveBtn}</div>
          <span class="proj-cat-badge">${p.category}</span>
        </div>
        <div class="project-body">
          <div class="project-title">${p.title}</div>
          <div class="project-desc">${p.description}</div>
          <div class="tech-tags">${techHTML}</div>
        </div>
      </div>`;
  }

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      loadProjects(btn.dataset.cat, searchInput?.value || '');
    });
  });

  let searchDebounce;
  searchInput?.addEventListener('input', () => {
    clearTimeout(searchDebounce);
    searchDebounce = setTimeout(() => {
      const activeCat = document.querySelector('.filter-btn.active')?.dataset.cat || 'all';
      loadProjects(activeCat, searchInput.value);
    }, 400);
  });

  // Initial load for projects page
  if (projectsGrid) loadProjects();

  /* ─── Certificate Modal ──────────── */
  const certModal = document.getElementById('certModal');
  document.querySelectorAll('.cert-card').forEach(card => {
    card.addEventListener('click', () => {
      const title = card.dataset.title || '';
      const issuer = card.dataset.issuer || '';
      const img = card.dataset.img || '';
      const url = card.dataset.url || '';
      document.getElementById('modalTitle').textContent = title;
      const modalImg = document.getElementById('modalImg');
      if (img) {
        modalImg.src = img;
        modalImg.style.display = 'block';
      } else {
        modalImg.style.display = 'none';
      }
      const modalLink = document.getElementById('modalLink');
      if (url && modalLink) {
        modalLink.href = url;
        modalLink.style.display = 'inline-flex';
      } else if (modalLink) {
        modalLink.style.display = 'none';
      }
      certModal?.classList.add('show');
    });
  });
  document.getElementById('closeCertModal')?.addEventListener('click', () => certModal?.classList.remove('show'));
  certModal?.addEventListener('click', (e) => { if (e.target === certModal) certModal.classList.remove('show'); });

  /* ─── Contact Form ───────────────── */
  const contactForm = document.getElementById('contactForm');
  contactForm?.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!validateContactForm()) return;
    const btn = contactForm.querySelector('.btn-send');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
    const data = new FormData(contactForm);
    fetch('/contact/submit/', {
      method: 'POST',
      headers: { 'X-CSRFToken': getCookie('csrftoken') },
      body: data,
    })
      .then(r => r.json())
      .then(res => {
        if (res.success) {
          showToast('Message sent successfully! I\'ll reply soon.', 'success');
          contactForm.reset();
        } else {
          showToast('Please check the form and try again.', 'error');
        }
      })
      .catch(() => showToast('Network error. Please try again.', 'error'))
      .finally(() => {
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-paper-plane"></i> Send Message';
      });
  });

  function validateContactForm() {
    let valid = true;
    const fields = ['contactName', 'contactEmail', 'contactSubject', 'contactMessage'];
    fields.forEach(id => {
      const el = document.getElementById(id);
      const err = document.getElementById(id + 'Error');
      if (!el) return;
      if (!el.value.trim()) {
        el.classList.add('error');
        if (err) { err.textContent = 'This field is required.'; err.style.display = 'block'; }
        valid = false;
      } else if (id === 'contactEmail' && !/\S+@\S+\.\S+/.test(el.value)) {
        el.classList.add('error');
        if (err) { err.textContent = 'Enter a valid email.'; err.style.display = 'block'; }
        valid = false;
      } else {
        el.classList.remove('error');
        if (err) err.style.display = 'none';
      }
    });
    return valid;
  }

  document.querySelectorAll('.f-input').forEach(input => {
    input.addEventListener('input', () => {
      input.classList.remove('error');
      const err = document.getElementById(input.id + 'Error');
      if (err) err.style.display = 'none';
    });
  });

  /* ─── Scroll To Top ─────────────── */
  const scrollTopBtn = document.getElementById('scrollToTop');
  function toggleScrollTop() {
    if (window.scrollY > 400) scrollTopBtn?.classList.add('show');
    else scrollTopBtn?.classList.remove('show');
  }
  scrollTopBtn?.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));

  /* ─── Toast Notifications ────────── */
  window.showToast = function (message, type = 'info', duration = 4000) {
    const container = document.getElementById('toastContainer');
    if (!container) return;
    const icons = { success: 'fa-check-circle', error: 'fa-times-circle', info: 'fa-info-circle' };
    const toast = document.createElement('div');
    toast.className = `toast-item ${type}`;
    toast.innerHTML = `
      <i class="fas ${icons[type] || icons.info} ${type}"></i>
      <span class="toast-msg">${message}</span>
      <button class="toast-x" onclick="this.parentElement.remove()">×</button>`;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), duration);
  };

  /* ─── CSRF Cookie Helper ─────────── */
  function getCookie(name) {
    const val = document.cookie.split(';').find(c => c.trim().startsWith(name + '='));
    return val ? decodeURIComponent(val.split('=')[1]) : '';
  }

  /* ─── Smooth Scroll for Anchors ──── */
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const target = document.querySelector(a.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth' });
      }
    });
  });

});
