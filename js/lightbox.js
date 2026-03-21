/* ============================================
   Barad Interiors - Custom Lightbox
   ============================================ */

document.addEventListener('DOMContentLoaded', function () {

  const lightbox = document.querySelector('.lightbox');
  if (!lightbox) return;

  const lightboxImage = lightbox.querySelector('.lightbox__image');
  const closeBtn = lightbox.querySelector('.lightbox__close');
  const prevBtn = lightbox.querySelector('.lightbox__nav--prev');
  const nextBtn = lightbox.querySelector('.lightbox__nav--next');
  const counter = lightbox.querySelector('.lightbox__counter');
  const triggers = document.querySelectorAll('[data-lightbox]');

  let images = [];
  let currentIndex = 0;

  triggers.forEach(function (trigger, index) {
    const src = trigger.dataset.lightbox || trigger.querySelector('img').src;
    images.push(src);

    trigger.addEventListener('click', function () {
      currentIndex = index;
      openLightbox();
    });
  });

  function openLightbox() {
    lightboxImage.src = images[currentIndex];
    updateCounter();
    lightbox.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightbox.classList.remove('active');
    document.body.style.overflow = '';
  }

  function showPrev() {
    currentIndex = (currentIndex - 1 + images.length) % images.length;
    lightboxImage.src = images[currentIndex];
    updateCounter();
  }

  function showNext() {
    currentIndex = (currentIndex + 1) % images.length;
    lightboxImage.src = images[currentIndex];
    updateCounter();
  }

  function updateCounter() {
    if (counter) {
      counter.textContent = (currentIndex + 1) + ' / ' + images.length;
    }
  }

  closeBtn.addEventListener('click', closeLightbox);
  prevBtn.addEventListener('click', showPrev);
  nextBtn.addEventListener('click', showNext);

  lightbox.addEventListener('click', function (e) {
    if (e.target === lightbox) {
      closeLightbox();
    }
  });

  document.addEventListener('keydown', function (e) {
    if (!lightbox.classList.contains('active')) return;

    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowLeft') showPrev();
    if (e.key === 'ArrowRight') showNext();
  });

});
