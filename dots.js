// The dots at the side: which section is on screen, and how far the page is read.
(() => {
  const rail = document.querySelector('.dots ol');
  const links = [...rail.querySelectorAll('a')];
  const sections = links.map(a => document.getElementById(a.hash.slice(1)));
  const stages = [...document.querySelectorAll('.stage, .other')];
  let waiting = false;

  function update() {
    waiting = false;
    const end = document.documentElement.scrollHeight - innerHeight;
    // Where each section counts as reached. The last ones may be too short to reach the top.
    const marks = sections.map((s, i) => i ? Math.min(s.getBoundingClientRect().top + scrollY - innerHeight * .35, end - (sections.length - 1 - i) * 40) : 0);
    let now = 0;
    marks.forEach((m, i) => { if (scrollY >= m - 1) now = i; });
    const next = marks[now + 1];
    const part = next === undefined ? 0 : Math.min(1, Math.max(0, (scrollY - marks[now]) / (next - marks[now] || 1)));
    const covers = stages.map(s => {
      const r = s.getBoundingClientRect();
      // The picture hangs out of the coloured part by this much, see .stage in style.css.
      return [r.top, r.bottom - (s.matches('.stage') ? Math.min(128, Math.max(32, innerWidth * .09)) : 0)];
    });
    links.forEach((a, i) => {
      if (i === now) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
      a.style.setProperty('--read', Math.min(1, Math.max(0, now + part - i + 1))); // the line from the dot before
      a.classList.toggle('read', i <= now);
      const r = a.getBoundingClientRect(), y = r.top + r.height / 2;
      a.classList.toggle('on-colour', covers.some(([top, bottom]) => y > top && y < bottom));
    });
  }
  const ask = () => { if (!waiting) { waiting = true; requestAnimationFrame(update); } };
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  addEventListener('load', ask);
  update();
})();
