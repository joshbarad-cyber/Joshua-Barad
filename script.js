/* ============================================================
   BARAD INTERIORS · JavaScript
   ============================================================ */

// ---------- Nav: scroll state ----------
const nav = document.getElementById('nav');

window.addEventListener('scroll', () => {
  if (window.scrollY > 60) {
    nav.classList.add('scrolled');
  } else {
    nav.classList.remove('scrolled');
  }
}, { passive: true });

// ---------- Mobile nav toggle ----------
const navToggle = document.getElementById('navToggle');
const navLinks  = document.getElementById('navLinks');

navToggle.addEventListener('click', () => {
  const open = navLinks.classList.toggle('open');
  navToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
});

// Close mobile nav on link click
navLinks.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => {
    navLinks.classList.remove('open');
  });
});

// ---------- Scroll reveal ----------
const revealEls = document.querySelectorAll(
  '.section > .container, .banner, .about__image-wrap, .about__text, ' +
  '.intersection__card, .intersection__center, ' +
  '.process__step, .client-card, .partner-block, ' +
  '.cta-section__content'
);

revealEls.forEach(el => el.classList.add('reveal'));

// Stagger children of grids
document.querySelectorAll('.process__steps, .clients__grid, .intersection__grid').forEach(grid => {
  Array.from(grid.children).forEach((child, i) => {
    child.classList.add('reveal');
    if (i === 1) child.classList.add('reveal-delay-1');
    if (i === 2) child.classList.add('reveal-delay-2');
    if (i === 3) child.classList.add('reveal-delay-3');
    if (i === 4) child.classList.add('reveal-delay-4');
  });
});

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.08, rootMargin: '0px 0px -40px 0px' }
);

document.querySelectorAll('.reveal').forEach(el => observer.observe(el));

// ---------- Smooth anchor scroll (polite) ----------
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', e => {
    const target = document.querySelector(anchor.getAttribute('href'));
    if (!target) return;
    e.preventDefault();
    const offset = nav.offsetHeight + 8;
    const top = target.getBoundingClientRect().top + window.scrollY - offset;
    window.scrollTo({ top, behavior: 'smooth' });
  });
});
