// Scroll-driven product cards on the home page. Within a card the phone stays put
// while its screen changes; the next product then slides over like a stacked card.
// Without this script, on very short screens, or with reduced motion on, the page
// keeps its static layout.
(() => {
  const root = document.documentElement;
  const allowed = matchMedia('(prefers-reduced-motion: no-preference) and (min-height: 34rem)');
  const clamp = v => Math.min(1, Math.max(0, v));
  const STEP = 0.4;   // screen heights of scrolling per step; style.css uses the same number

  const scenes = [...document.querySelectorAll('.scene')].map(el => ({
    el, parts: [...el.querySelectorAll('[data-from]')], last: el.querySelectorAll('.beats li').length - 1,
  }));

  let queued = false;
  function draw() {
    queued = false;
    if (!root.classList.contains('motion')) return;
    const vh = innerHeight;
    scenes.forEach(({ el, parts, last }, i) => {
      const step = Math.min(last, Math.max(0, Math.floor(-el.getBoundingClientRect().top / (vh * STEP))));
      for (const p of parts) {
        p.classList.toggle('on', step >= +p.dataset.from && step <= +p.dataset.to);
        p.classList.toggle('past', step > +p.dataset.to);
      }
      const next = scenes[i + 1];
      el.style.setProperty('--back', next ? clamp(1 - next.el.getBoundingClientRect().top / vh).toFixed(3) : 0);
    });
  }
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(draw); } };
  const setup = () => { root.classList.toggle('motion', allowed.matches); queue(); };
  allowed.addEventListener('change', setup);
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  addEventListener('load', queue);
  setup();
})();
