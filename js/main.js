/**
 * СВАДЕБНЫЙ САЙТ — СВЕТЛАНА И ДМИТРИЙ
 * Основные интерактивные функции:
 * 1. Тумблер разблокировки на обложке (свайп вправо / клик)
 * 2. Анимация появления элементов при скролле
 * 3. Модальная анкета гостя (RSVP) с сохранением в Google Sheets и локально
 * 4. Праздничный салют из конфетти при отправке
 */

// ==========================================================================
// ФОТОГРАФИИ ДЛЯ БЕСКОНЕЧНОЙ КАРУСЕЛИ В БЛОКЕ «ТОРЖЕСТВО СОСТОИТСЯ»
// Добавляйте, удаляйте или меняйте порядок путей к фото здесь:
// ==========================================================================
const DATE_CAROUSEL_PHOTOS = [
  'assets/images/IMG_8783.webp',
  'assets/images/IMG_8793.webp',
  'assets/images/IMG_8785.webp',
  'assets/images/IMG_8788.webp'
];

document.addEventListener('DOMContentLoaded', () => {
  initCoverSlider();
  initDateCarousel();
  initScrollReveal();
  initParallaxAndRibbons();
  initRsvpModal();
});

/* ==========================================================================
   1. РАЗБЛОКИРОВКА ОБЛОЖКИ (ИНТЕРАКТИВНЫЙ ТУМБЛЕР-СЛАЙДЕР «ПРОВЕДИ, ЧТОБЫ ОТКРЫТЬ»)
   ========================================================================== */
function initCoverSlider() {
  const cover = document.getElementById('cover-overlay');
  const track = document.getElementById('cover-slider-track');
  const handle = document.getElementById('cover-slider-handle');
  const text = document.getElementById('cover-slider-text');

  if (!cover || !track || !handle) return;

  let isDragging = false;
  let startX = 0;
  let currentX = 0;
  let maxDrag = 0;
  let isUnlocked = false;

  function calculateMaxDrag() {
    const trackWidth = track.clientWidth;
    const handleWidth = handle.offsetWidth;
    maxDrag = Math.max(0, trackWidth - handleWidth - 8);
    return maxDrag;
  }

  function triggerUnlock() {
    if (isUnlocked) return;
    isUnlocked = true;

    calculateMaxDrag();
    handle.style.transition = 'transform 0.25s ease-out';
    handle.style.transform = `translateX(${maxDrag}px)`;
    if (text) text.style.opacity = '0';

    if (navigator.vibrate) {
      try { navigator.vibrate(60); } catch(err) {}
    }

    setTimeout(() => {
      cover.classList.add('unlocked');
      document.body.classList.remove('locked');

      setTimeout(() => {
        window.dispatchEvent(new Event('scroll'));
        const welcomeBlock = document.getElementById('block-welcome');
        if (welcomeBlock) {
          welcomeBlock.scrollIntoView({ behavior: 'smooth' });
        }
      }, 200);
    }, 280);
  }

  function onPointerDown(e) {
    if (isUnlocked) return;
    isDragging = true;
    calculateMaxDrag();
    startX = e.clientX || (e.touches && e.touches[0].clientX) || 0;
    currentX = 0;
    handle.style.transition = 'none';
    if (track.setPointerCapture && e.pointerId) {
      try { track.setPointerCapture(e.pointerId); } catch (_) {}
    }
  }

  function onPointerMove(e) {
    if (!isDragging || isUnlocked) return;
    const clientX = e.clientX || (e.touches && e.touches[0].clientX) || 0;
    const deltaX = clientX - startX;
    currentX = Math.max(0, Math.min(deltaX, maxDrag));

    handle.style.transform = `translateX(${currentX}px)`;
    if (text && maxDrag > 0) {
      const progress = currentX / maxDrag;
      text.style.opacity = Math.max(0, 1 - progress * 1.5).toString();
    }

    // Trigger unlock if dragged over 75%
    if (maxDrag > 0 && currentX / maxDrag >= 0.75) {
      isDragging = false;
      triggerUnlock();
    }
  }

  function onPointerUp(e) {
    if (!isDragging || isUnlocked) return;
    isDragging = false;

    if (maxDrag > 0 && currentX / maxDrag >= 0.75) {
      triggerUnlock();
    } else {
      // Smoothly snap back to origin
      handle.style.transition = 'transform 0.3s cubic-bezier(0.25, 1, 0.5, 1)';
      handle.style.transform = 'translateX(0px)';
      if (text) {
        text.style.transition = 'opacity 0.3s ease';
        text.style.opacity = '1';
      }
    }
  }

  // Pointer drag listeners
  track.addEventListener('pointerdown', onPointerDown);
  window.addEventListener('pointermove', onPointerMove);
  window.addEventListener('pointerup', onPointerUp);
  window.addEventListener('pointercancel', onPointerUp);

  // Keyboard accessibility
  track.addEventListener('keydown', (e) => {
    if (!isUnlocked && (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowRight')) {
      e.preventDefault();
      triggerUnlock();
    }
  });

  // Tap/click fallback
  track.addEventListener('click', (e) => {
    if (!isUnlocked && !isDragging && currentX === 0) {
      triggerUnlock();
    }
  });
}

/* ==========================================================================
   2. АНИМАЦИИ ПОЯВЛЕНИЯ ПРИ СКРОЛЛЕ
   ========================================================================== */
function initScrollReveal() {
  const elements = document.querySelectorAll('.scroll-reveal');

  function checkReveal() {
    const trigger = window.innerHeight * 0.95;
    elements.forEach(el => {
      const rect = el.getBoundingClientRect();
      if (rect.top < trigger) {
        el.classList.add('is-in-view');
      }
    });
  }

  // IntersectionObserver + scroll listener fallback
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in-view');
        }
      });
    }, {
      threshold: 0.05,
      rootMargin: '0px 0px -20px 0px'
    });

    elements.forEach(el => observer.observe(el));
  }

  window.addEventListener('scroll', checkReveal, { passive: true });
  window.addEventListener('resize', checkReveal);
  checkReveal();
  setTimeout(checkReveal, 400);
}

/* ==========================================================================
   2.1. ПАРАЛЛАКС ПОЛОСОК И АНИМАЦИЯ ЛИНИЙ
   ========================================================================== */
function initParallaxAndRibbons() {
  const ribbons = document.querySelectorAll('.parallax-ribbon');
  const animatedPaths = document.querySelectorAll('.animated-line-path');

  // Initialize strokeDasharray and strokeDashoffset dynamically to each path's exact length
  animatedPaths.forEach(path => {
    try {
      const len = Math.ceil(path.getTotalLength()) || 6000;
      path.style.strokeDasharray = `${len} ${len}`;
      path.style.strokeDashoffset = `${len}`;
    } catch (e) {
      path.style.strokeDasharray = '6000 6000';
      path.style.strokeDashoffset = '6000';
    }
  });

  let ticking = false;

  function update() {
    const windowH = window.innerHeight;

    // 1. Плавный параллакс для полосок и декоративных элементов
    ribbons.forEach(el => {
      const speed = parseFloat(el.getAttribute('data-speed')) || 0.1;
      const rect = el.getBoundingClientRect();
      // Вычисляем смещение относительно центра видимой области
      if (rect.bottom > -100 && rect.top < windowH + 100) {
        const offset = (rect.top - windowH / 2) * speed;
        el.style.transform = `translate3d(0, ${offset.toFixed(1)}px, 0)`;
      }
    });

    // 2. Анимация прорисовки контура SVG-линий
    animatedPaths.forEach(path => {
      const rect = path.getBoundingClientRect();
      if (rect.top < windowH * 0.92) {
        path.classList.add('drawn');
        path.style.strokeDashoffset = '0';
      }
    });

    ticking = false;
  }

  window.addEventListener('scroll', () => {
    if (!ticking) {
      requestAnimationFrame(update);
      ticking = true;
    }
  }, { passive: true });

  window.addEventListener('resize', update);
  update();
  setTimeout(update, 500);
}

/* ==========================================================================
   3. АНКЕТА ГОСТЯ (МОДАЛЬНОЕ ОКНО И ОТПРАВКА)
   ========================================================================== */
function initRsvpModal() {
  const modal = document.getElementById('rsvp-modal-overlay');
  const openButtons = document.querySelectorAll('.btn-trigger-rsvp');
  const closeButton = document.getElementById('btn-close-rsvp');
  const form = document.getElementById('rsvp-actual-form');
  const formBody = document.getElementById('rsvp-form-body');
  const successCard = document.getElementById('rsvp-success-message');

  if (!modal) return;

  function openModal(e) {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
    }
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeModal(e) {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
    }
    modal.classList.remove('active');
    document.body.style.overflow = '';
  }

  openButtons.forEach(btn => {
    btn.addEventListener('click', openModal);
    btn.addEventListener('touchend', (e) => {
      openModal(e);
    });
  });

  if (closeButton) {
    closeButton.addEventListener('click', closeModal);
  }

  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeModal();
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('active')) closeModal();
  });

  // Отправка формы
  if (form) {
    const submit = form.querySelector('[type=submit]');
    const error = document.getElementById('rsvp-error');
    let previousAnswers;
    let submissionId;
    form.addEventListener('submit', async (e) => {
      e.preventDefault();

      const nameInput = document.getElementById('guest-fullname');
      const presenceRadio = document.querySelector('input[name="attendance"]:checked');
      const companionInput = document.getElementById('guest-companion');
      const drinkCheckboxes = document.querySelectorAll('input[name="drinks"]:checked');

      if (!nameInput || !nameInput.value.trim()) {
        alert('Пожалуйста, укажите Ваше имя и фамилию');
        nameInput.focus();
        return;
      }

      if (!presenceRadio) {
        alert('Пожалуйста, выберите, планируете ли Вы присутствовать');
        return;
      }

      const selectedDrinks = Array.from(drinkCheckboxes).map(cb => cb.value);

      const rsvpData = {
        name: nameInput.value.trim(),
        presence: presenceRadio.value,
        companion: companionInput ? companionInput.value.trim() : '',
        drinks: selectedDrinks.length ? selectedDrinks.join(', ') : 'Не выбрано',
        submittedAt: new Date().toLocaleString('ru-RU')
      };

      if (submit.disabled) return;
      submit.disabled = true;
      error.hidden = true;
      const connected = window.WEDDING_CONFIG?.rsvpNotifications?.useGoogleSheets;
      try {
        if (connected) {
          const answers = JSON.stringify([rsvpData.name, rsvpData.presence, rsvpData.drinks]);
          if (answers !== previousAnswers) {
            submissionId = crypto.randomUUID();
            previousAnswers = answers;
          }
          submit.textContent = 'Отправляем…';
          await sendToGoogleSheets({ ...rsvpData, id: submissionId });
        } else {
          const stored = JSON.parse(localStorage.getItem('wedding_rsvp_list') || '[]');
          stored.push(rsvpData);
          localStorage.setItem('wedding_rsvp_list', JSON.stringify(stored));
          successCard.querySelector('p').textContent = 'Ответ сохранён на этом устройстве. Сбор ответов в таблицу пока выключен.';
        }
      } catch {
        error.textContent = connected
          ? 'Не удалось подтвердить отправку. Проверьте интернет и нажмите «Отправить ответ» ещё раз.'
          : 'Не удалось сохранить ответ на этом устройстве.';
        error.hidden = false;
        return;
      } finally {
        submit.disabled = false;
        submit.textContent = 'Отправить ответ';
      }

      launchConfetti();

      // 4. Показываем благодарность
      if (formBody && successCard) {
        formBody.style.display = 'none';
        successCard.style.display = 'block';
        successCard.classList.add('active');
      }
    });
  }
}

/* Отправка в Google Таблицу через Google Apps Script */
async function sendToGoogleSheets(data) {
  const url = window.WEDDING_CONFIG.rsvpNotifications.googleScriptUrl;
  if (!url) throw new Error('Адрес Google Apps Script не задан');
  const response = await fetch(url, {
    method: 'POST',
    body: JSON.stringify(data),
    signal: AbortSignal.timeout(30000)
  });
  if (!response.ok || !(await response.json()).ok) throw new Error('Ответ не подтверждён');
}

/* ==========================================================================
   4. КОНФЕТТИ САЛЮТ
   ========================================================================== */
function launchConfetti() {
  const canvas = document.createElement('canvas');
  canvas.style.position = 'fixed';
  canvas.style.inset = '0';
  canvas.style.width = '100vw';
  canvas.style.height = '100vh';
  canvas.style.zIndex = '100000';
  canvas.style.pointerEvents = 'none';
  document.body.appendChild(canvas);

  const ctx = canvas.getContext('2d');
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;

  const count = 70;
  const colors = ['#891a24', '#c5a059', '#ffffff', '#e26b77', '#111111'];
  const particles = [];

  for (let i = 0; i < count; i++) {
    particles.push({
      x: canvas.width / 2,
      y: canvas.height / 2,
      w: Math.random() * 8 + 4,
      h: Math.random() * 6 + 4,
      color: colors[Math.floor(Math.random() * colors.length)],
      vx: (Math.random() - 0.5) * 14,
      vy: (Math.random() - 0.7) * 16,
      tilt: Math.random() * 10,
      tiltSpeed: Math.random() * 0.1 + 0.05,
      gravity: 0.35,
      opacity: 1
    });
  }

  function animate() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    let alive = false;

    particles.forEach(p => {
      p.x += p.vx;
      p.y += p.vy;
      p.vy += p.gravity;
      p.tilt += p.tiltSpeed;
      p.opacity -= 0.009;

      if (p.opacity > 0) {
        alive = true;
        ctx.save();
        ctx.globalAlpha = Math.max(0, p.opacity);
        ctx.fillStyle = p.color;
        ctx.translate(p.x, p.y);
        ctx.rotate(p.tilt);
        ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
        ctx.restore();
      }
    });

    if (alive) {
      requestAnimationFrame(animate);
    } else {
      canvas.remove();
    }
  }

  animate();
}

/* ==========================================================================
   5. БЕСКОНЕЧНАЯ СВАЙПАЕМАЯ КАРУСЕЛЬ ФОТО («ТОРЖЕСТВО СОСТОИТСЯ»)
   ========================================================================== */
function initDateCarousel() {
  const viewport = document.getElementById('date-carousel-viewport');
  const track = document.getElementById('date-carousel-track');
  if (!viewport || !track || !DATE_CAROUSEL_PHOTOS.length) return;

  const N = DATE_CAROUSEL_PHOTOS.length;
  const GAP = 12;

  // Рендерим 3 полных копии массива (предыдущий цикл + активный цикл + следующий цикл)
  // Это гарантирует отсутствие пустых зон и бесшовную бесконечную прокрутку в обе стороны
  const frag = document.createDocumentFragment();
  for (let copy = 0; copy < 3; copy++) {
    DATE_CAROUSEL_PHOTOS.forEach((src, i) => {
      const slide = document.createElement('div');
      slide.className = 'date-carousel-slide';
      const img = document.createElement('img');
      img.src = src;
      img.alt = `Светлана и Дмитрий — фото ${i + 1}`;
      img.draggable = false;
      img.loading = copy === 1 ? 'eager' : 'lazy';
      slide.appendChild(img);
      frag.appendChild(slide);
    });
  }
  track.appendChild(frag);

  let slideWidth = 300;
  let step = slideWidth + GAP;
  let leftOffset = 20;
  let currentIndex = N; // Стартуем с первого фото средней копии
  let currentTranslate = 0;
  let normalizeTimer = null;

  function applyTranslate(px, animated) {
    currentTranslate = px;
    track.style.transition = animated
      ? 'transform 0.38s cubic-bezier(0.22, 1, 0.36, 1)'
      : 'none';
    track.style.transform = `translate3d(${px}px, 0, 0)`;
    if (!animated) {
      // Форсируем reflow, чтобы мгновенный сброс не анимировался со следующим шагом
      void track.offsetHeight;
    }
  }

  function normalizeIndex() {
    const normalized = N + (((currentIndex % N) + N) % N);
    if (normalized !== currentIndex) {
      currentIndex = normalized;
      applyTranslate(leftOffset - currentIndex * step, false);
    }
  }

  function snapToIndex(targetIdx, animated = true) {
    clearTimeout(normalizeTimer);
    currentIndex = targetIdx;
    applyTranslate(leftOffset - currentIndex * step, animated);
    if (animated) {
      normalizeTimer = setTimeout(normalizeIndex, 400);
    } else {
      normalizeIndex();
    }
  }

  function measure() {
    const parentWidth = viewport.parentElement ? viewport.parentElement.clientWidth : 390;
    const dateBoxWidth = Math.min(parentWidth - 40, 360);
    const leftGutter = Math.round((parentWidth - dateBoxWidth) / 2);

    viewport.style.marginLeft = `${leftGutter}px`;
    viewport.style.width = `calc(100% - ${leftGutter}px)`;

    leftOffset = 0;
    slideWidth = Math.min(Math.round(parentWidth * 0.78), 360);
    step = slideWidth + GAP;

    track.querySelectorAll('.date-carousel-slide').forEach(slide => {
      slide.style.flex = `0 0 ${slideWidth}px`;
      slide.style.maxWidth = `${slideWidth}px`;
    });

    normalizeIndex();
    applyTranslate(leftOffset - currentIndex * step, false);
  }

  track.addEventListener('transitionend', (e) => {
    if (e.target === track && e.propertyName === 'transform') {
      clearTimeout(normalizeTimer);
      normalizeIndex();
    }
  });

  // Обработка свайпов пальцем и перетаскивания мышью без блокировки вертикального скролла
  let isDown = false;
  let lockAxis = null; // 'x' | 'y' | null
  let startX = 0;
  let startY = 0;
  let startTime = 0;
  let dragStartTranslate = 0;
  let activePointerId = null;

  viewport.addEventListener('dragstart', (e) => e.preventDefault());

  viewport.addEventListener('pointerdown', (e) => {
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    clearTimeout(normalizeTimer);
    normalizeIndex();

    isDown = true;
    lockAxis = null;
    startX = e.clientX;
    startY = e.clientY;
    startTime = Date.now();
    dragStartTranslate = leftOffset - currentIndex * step;
    activePointerId = e.pointerId;
    applyTranslate(dragStartTranslate, false);
  });

  viewport.addEventListener('pointermove', (e) => {
    if (!isDown || e.pointerId !== activePointerId) return;
    const dx = e.clientX - startX;
    const dy = e.clientY - startY;

    if (lockAxis === null) {
      if (Math.abs(dy) > Math.abs(dx) && Math.abs(dy) > 6) {
        lockAxis = 'y';
        isDown = false;
        return;
      }
      if (Math.abs(dx) > 6 && Math.abs(dx) >= Math.abs(dy)) {
        lockAxis = 'x';
        viewport.classList.add('is-dragging');
        if (viewport.setPointerCapture) {
          try { viewport.setPointerCapture(e.pointerId); } catch (_) {}
        }
      } else {
        return;
      }
    }

    if (lockAxis === 'x') {
      e.preventDefault();
      let nextTranslate = dragStartTranslate + dx;

      // Бесшовная перестановка при сверхдлинном непрерывном перетаскивании
      const minSafe = leftOffset - (3 * N - 1.5) * step;
      const maxSafe = leftOffset - 0.5 * step;
      if (nextTranslate > maxSafe) {
        nextTranslate -= N * step;
        dragStartTranslate -= N * step;
      } else if (nextTranslate < minSafe) {
        nextTranslate += N * step;
        dragStartTranslate += N * step;
      }

      applyTranslate(nextTranslate, false);
    }
  });

  function finishDrag(e) {
    if (!isDown || e.pointerId !== activePointerId) return;
    isDown = false;
    viewport.classList.remove('is-dragging');

    if (lockAxis !== 'x') {
      lockAxis = null;
      return;
    }
    lockAxis = null;

    const dx = currentTranslate - dragStartTranslate;
    const dt = Math.max(1, Date.now() - startTime);
    const velocity = dx / dt; // px per ms
    const rawIdx = (leftOffset - currentTranslate) / step;
    let targetIdx = Math.round(rawIdx);

    // Если был быстрый свайп или заметный сдвиг (>18% ширины слайда), перелистываем минимум на 1 кадр
    if (targetIdx === currentIndex && (Math.abs(velocity) > 0.3 || Math.abs(dx) > step * 0.18)) {
      targetIdx = dx < 0 ? currentIndex + 1 : currentIndex - 1;
    }

    snapToIndex(targetIdx, true);
  }

  viewport.addEventListener('pointerup', finishDrag);
  viewport.addEventListener('pointercancel', finishDrag);

  window.addEventListener('resize', measure);
  measure();
}
