// Tile reveal: one tile at a time, by hover (fine pointers), focus (keyboard)
// or a first tap (touch). A second tap — or a click on a revealed tile —
// opens the project.
(() => {
  const tiles = [...document.querySelectorAll('.tile')];
  let active = null;

  const show = (tile) => {
    if (active === tile) return;
    if (active) active.classList.remove('is-active');
    active = tile;
    if (tile) tile.classList.add('is-active');
  };

  tiles.forEach((tile) => {
    const link = tile.querySelector('.tile__link');

    let hideTimer = 0;
    tile.addEventListener('pointerenter', (e) => {
      if (e.pointerType !== 'mouse') return;
      clearTimeout(hideTimer);
      // 8 — turn the tile the way the cursor came in (only while it's face-up)
      if (active !== tile) {
        const r = tile.getBoundingClientRect();
        const dx = (e.clientX - r.left) / r.width - 0.5;
        const dy = (e.clientY - r.top) / r.height - 0.5;
        tile.dataset.flip = Math.abs(dx) >= Math.abs(dy) ? (dx < 0 ? 'right' : 'left') : (dy < 0 ? 'down' : 'up');
      }
      show(tile);
    });
    tile.addEventListener('pointerleave', (e) => {
      if (e.pointerType !== 'mouse' || active !== tile || tile.contains(document.activeElement)) return;
      // 7 — a short grace period, so crossing a gap doesn't flicker the tile
      hideTimer = setTimeout(() => { if (active === tile && !tile.matches(':hover')) show(null); }, 140);
    });

    // 11 — on touch, a light press tips the tile, hinting that it turns over
    tile.addEventListener('pointerdown', (e) => {
      if (e.pointerType !== 'touch' || active === tile) return;
      tile.classList.add('is-pressed');
    });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach((type) =>
      tile.addEventListener(type, () => tile.classList.remove('is-pressed')));

    tile.addEventListener('focusin', () => show(tile));
    tile.addEventListener('focusout', (e) => {
      if (!tile.contains(e.relatedTarget) && !tile.matches(':hover')) {
        if (active === tile) show(null);
      }
    });

    tile.addEventListener('click', (e) => {
      if (active !== tile) {
        // First tap reveals; it never navigates.
        e.preventDefault();
        if (!tile.dataset.flip || e.pointerType !== 'mouse') tile.dataset.flip = 'right';
        show(tile);
        return;
      }
      if (e.target !== link && !link.contains(e.target)) link.click();
    });
  });

  // Wander drift: each Wander tile starts at the matching Work tile's place
  // and size in the cluster and eases out to its own, wider position as the section
  // scrolls into view. With reduced motion, tiles simply sit in place.
  const workList = document.querySelector('.tiles--work');
  const wanderList = document.querySelector('.tiles--wander');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');

  if (workList && wanderList) {
    const work = [...workList.children];
    const wander = [...wanderList.children];
    let ticking = false;

    const measure = () => {
      wander.forEach((tile, i) => {
        const home = work[i];
        const dx = home ? home.offsetLeft - tile.offsetLeft : 0;
        const dy = home ? home.offsetTop - tile.offsetTop : 0;
        tile.style.setProperty('--dx', `${dx}px`);
        tile.style.setProperty('--dy', `${dy}px`);
        const ds = home && tile.offsetWidth ? home.offsetWidth / tile.offsetWidth : 1;
        tile.style.setProperty('--ds', ds.toFixed(4));
      });
    };

    const update = () => {
      ticking = false;
      if (still.matches) { wanderList.style.setProperty('--p', 1); return; }
      const vh = window.innerHeight;
      const top = wanderList.getBoundingClientRect().top;
      // Stays packed until the tiles are well in view (their top has risen
      // past 55% of the screen), then spreads over the next ~65% of a screen
      // of scrolling.
      const start = vh * 0.55, span = vh * 0.65;
      const t = Math.min(1, Math.max(0, (start - top) / span));
      const eased = t * t * (3 - 2 * t);
      wanderList.style.setProperty('--p', eased.toFixed(4));
    };

    const request = () => {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    };

    measure();
    update();
    window.addEventListener('scroll', request, { passive: true });
    window.addEventListener('resize', () => { measure(); request(); });
    still.addEventListener('change', request);
    if (document.fonts) document.fonts.ready.then(() => { measure(); update(); });
  }

  // Tap elsewhere or press Escape to turn the tile back over.
  document.addEventListener('click', (e) => {
    if (active && !active.contains(e.target)) show(null);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && active) {
      const el = active;
      show(null);
      if (el.contains(document.activeElement)) document.activeElement.blur();
    }
  });
})();

// Tactile tiles & small motions: cursor light and tilt on tiles, Work tiles
// settling into place, and the Wander note writing itself out.
(() => {
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)');

  // 3 + 5 — light follows the cursor, the tile tilts toward it (desktop only).
  document.querySelectorAll('.tile').forEach((tile) => {
    let frame = 0;
    tile.addEventListener('pointermove', (e) => {
      if (e.pointerType !== 'mouse' || !finePointer.matches || still.matches) return;
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        const r = tile.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width;
        const y = (e.clientY - r.top) / r.height;
        tile.style.setProperty('--mx', `${(x * 100).toFixed(1)}%`);
        tile.style.setProperty('--my', `${(y * 100).toFixed(1)}%`);
        tile.style.setProperty('--glow', '1');
        tile.style.setProperty('--rx', `${((0.5 - y) * 7).toFixed(2)}deg`);
        tile.style.setProperty('--ry', `${((x - 0.5) * 7).toFixed(2)}deg`);
        tile.classList.add('is-tilting');
      });
    });
    tile.addEventListener('pointerleave', () => {
      cancelAnimationFrame(frame);
      tile.classList.remove('is-tilting');
      ['--glow', '--rx', '--ry'].forEach((p) => tile.style.removeProperty(p));
    });
  });

  if (!('IntersectionObserver' in window)) return;

  // 6 — Work tiles are laid one after another the first time Work is in view.
  const work = document.querySelector('.tiles--work');
  if (work && !still.matches) {
    [...work.children].forEach((t, i) => t.style.setProperty('--i', i));
    work.classList.add('is-waiting');
    new IntersectionObserver((entries, io) => {
      if (!entries.some((en) => en.isIntersecting)) return;
      work.classList.replace('is-waiting', 'is-laid');
      io.disconnect();
    }, { threshold: 0.2 }).observe(work);
  }

  // 7 — the handwritten note beside Wander writes itself out once.
  const note = document.querySelector('.scribble');
  if (note) {
    new IntersectionObserver((entries, io) => {
      if (!entries.some((en) => en.isIntersecting)) return;
      note.classList.add('is-written');
      io.disconnect();
    }, { rootMargin: '0px 0px -25% 0px' }).observe(note.closest('h2'));
  }
})();

// Landing screen, round 2: sticky header state, sparkle burst, rotating
// role phrase and layered cursor depth.
(() => {
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)');

  // 8 — the header gains a soft surface once the page has scrolled.
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => header.classList.toggle('is-stuck', window.scrollY > 24);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // 5 — the sparkle after the name scatters a few tiny sparkles.
  const sparkBtn = document.querySelector('.spark-btn');
  if (sparkBtn) {
    sparkBtn.addEventListener('click', () => {
      if (still.matches) return;
      const r = sparkBtn.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const ns = 'http://www.w3.org/2000/svg';
      for (let i = 0; i < 9; i++) {
        const a = (i / 9) * Math.PI * 2 + Math.random() * 0.5;
        const d = 34 + Math.random() * 38;
        const bit = document.createElementNS(ns, 'svg');
        bit.setAttribute('class', 'spark-bit');
        bit.setAttribute('aria-hidden', 'true');
        bit.innerHTML = '<use href="#spark"/>';
        bit.style.left = `${cx}px`;
        bit.style.top = `${cy}px`;
        bit.style.setProperty('--bx', `${Math.cos(a) * d}px`);
        bit.style.setProperty('--by', `${Math.sin(a) * d}px`);
        const s = 6 + Math.random() * 8;
        bit.style.width = bit.style.height = `${s}px`;
        document.body.appendChild(bit);
        setTimeout(() => bit.remove(), 1000);
      }
    });
  }

  // 3 — the last phrase of the role rotates once, then settles back on the
  // title (under five seconds in all). Clicking the phrase cycles it again.
  const rot = document.querySelector('.rotator');
  if (rot) {
    const phrases = (rot.dataset.phrases || '').split('|').filter(Boolean);
    let i = 0, timer = 0;
    const swap = (to) => {
      rot.classList.add('is-out');
      setTimeout(() => { rot.textContent = phrases[to]; rot.classList.remove('is-out'); }, 260);
    };
    const runOnce = (delay) => {
      clearTimeout(timer);
      if (still.matches || phrases.length < 2) return;
      let step = 0;
      const next = () => {
        step++;
        i = step % phrases.length;
        swap(i);
        if (step < phrases.length) timer = setTimeout(next, 1550);
      };
      timer = setTimeout(next, delay);
    };
    const seen = document.documentElement.classList.contains('seen');
    runOnce(seen ? 1600 : 3200);
    rot.addEventListener('click', () => runOnce(0));
  }

  // 4 — layered depth: decorations drift a few pixels with the cursor.
  const hero = document.querySelector('.intro');
  if (hero) {
    let frame = 0;
    hero.addEventListener('pointermove', (e) => {
      if (e.pointerType !== 'mouse' || !finePointer.matches || still.matches) return;
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        const r = hero.getBoundingClientRect();
        hero.style.setProperty('--px', (((e.clientX - r.left) / r.width) - 0.5).toFixed(3));
        hero.style.setProperty('--py', (((e.clientY - r.top) / r.height) - 0.5).toFixed(3));
      });
    });
    hero.addEventListener('pointerleave', () => {
      hero.style.removeProperty('--px');
      hero.style.removeProperty('--py');
    });
  }
})();

// 2 — hand-laid imperfection: each tile gets a tiny, stable rotation, a slight
// shade shift and a worn spot, as real pressed tiles do.
(() => {
  const rand = (seed) => { const x = Math.sin(seed * 9301 + 49297) * 233280; return x - Math.floor(x); };
  document.querySelectorAll('.tile').forEach((tile, i) => {
    const a = rand(i + 1), b = rand(i + 11), c = rand(i + 21), d = rand(i + 31);
    tile.style.setProperty('--rz', `${((a - 0.5) * 1.2).toFixed(2)}deg`);
    tile.style.setProperty('--shade', (0.97 + b * 0.06).toFixed(3));
    tile.style.setProperty('--wx', `${Math.round(c * 100)}%`);
    tile.style.setProperty('--wy', `${d < 0.5 ? 4 : 96}%`);
  });
})();

// Point-cloud tiles: every tile is drawn as a cloud of dots sampled from its
// own artwork. At rest the cloud is still and holds the motif; as the cursor
// nears, the dots loosen and drift, then settle back. On touch, a tap gives a
// brief scatter. With reduced motion the still cloud shows, without movement.
(() => {
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)');
  const RANGE = 150;                 // px from the tile edge where it starts to loosen
  const REST = 0.15;                 // how loose the cloud is when nothing is near
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const cache = new Map();           // image src -> sampled points

  const visibleArt = (tile) =>
    [...tile.querySelectorAll('.tile__front img')].find((im) => im.offsetParent !== null || getComputedStyle(im).display !== 'none');

  const sample = (img, n) => {
    const key = img.currentSrc || img.src;
    if (cache.has(key + n)) return cache.get(key + n);
    const c = document.createElement('canvas');
    c.width = c.height = n;
    const g = c.getContext('2d', { willReadFrequently: true });
    g.drawImage(img, 0, 0, n, n);
    const data = g.getImageData(0, 0, n, n).data;   // throws if the image taints the canvas
    const pts = [];
    const dropWhite = /logo-/.test(key);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const i = (y * n + x) * 4;
      if (data[i + 3] < 40) continue;
      if (dropWhite && data[i] > 232 && data[i + 1] > 232 && data[i + 2] > 232) continue;   // logos float without their white card
      const a = Math.random() * Math.PI * 2;
      pts.push({
        u: (x + 0.5) / n, v: (y + 0.5) / n,
        r: data[i], g: data[i + 1], b: data[i + 2],
        z: Math.random() * 2 - 1,
        dx: Math.cos(a), dy: Math.sin(a),
        ph: Math.random() * Math.PI * 2,
      });
    }
    cache.set(key + n, pts);
    return pts;
  };

  const items = [...document.querySelectorAll('.tile')].map((tile) => {
    const front = tile.querySelector('.tile__front');
    const canvas = document.createElement('canvas');
    canvas.className = 'tile__cloud';
    canvas.setAttribute('aria-hidden', 'true');
    front.appendChild(canvas);
    front.querySelectorAll('img').forEach((im) => { im.loading = 'eager'; im.addEventListener('load', () => kick()); });
    let wasActive = false;
    new MutationObserver(() => {
      const on = tile.classList.contains('is-active');
      if (on === wasActive) return;          // only react to reveal / hide
      wasActive = on;
      const it = items.find((x) => x.tile === tile);
      if (it) it.drawn = false;
      kick();
    }).observe(tile, { attributes: true, attributeFilter: ['class'] });
    return { tile, front, canvas, ctx: canvas.getContext('2d'), d: REST, target: REST, burst: 0, part: 0, pts: null, size: 0, n: 0 };
  });

  let mx = -1e4, my = -1e4, running = false, broken = false;

  const prepare = (it) => {
    const w = it.front.clientWidth;
    if (!w) return false;
    const isLogo = it.tile.querySelector('.tile__front img[src*="logo-"]');
    const dense = isLogo || it.tile.querySelector('.tile__front img[src*="air-india"]');   // logos need finer dots
    const n = isLogo ? 160 : dense ? 130 : w < 200 ? 56 : w < 300 ? 72 : 90;
    if (it.size !== w || it.n !== n || !it.pts) {
      const img = visibleArt(it.tile);
      if (!img || !img.complete || !img.naturalWidth) return false;
      try { it.pts = sample(img, n); it.src = img.currentSrc || img.src; } catch (e) { broken = true; return false; }
      it.size = w; it.n = n;
      it.canvas.width = it.canvas.height = Math.round(w * dpr * 1.5);
    }
    return true;
  };

  const draw = (it, t) => {
    const { ctx, pts, size, n } = it;
    const S = size * dpr, cell = S / n, d = it.d;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, it.canvas.width, it.canvas.height);
    ctx.translate(S * 0.25, S * 0.25);   // canvas is 1.5× the tile so drifting dots aren't clipped
    const logo = /logo-/.test(it.src || '');
    if (logo) {                          // logos sit on a white card so they stay readable
      ctx.globalAlpha = 1 - it.part;
      ctx.fillStyle = '#fff';
      ctx.beginPath(); ctx.roundRect(0, 0, S, S, 10 * dpr); ctx.fill();
      ctx.globalAlpha = 1;
    }
    const spread = S * 0.11 * d * d, dot = cell * (0.9 - 0.25 * d);
    // the cursor pushes dots away a little, as if blowing on them
    const r = it.tile.getBoundingClientRect();
    const cxp = ((mx - r.left) / r.width) * S, cyp = ((my - r.top) / r.height) * S;
    for (const p of pts) {
      let x = p.u * S, y = p.v * S;
      const depth = 0.55 + 0.45 * (p.z + 1) / 2;
      // revealed: dots stream outward from the middle toward (and past) the edges
      if (it.part > 0.001) {
        // measured to the square edge, so the dots gather into a frame around the text
        const ox = x - S / 2, oy = y - S / 2;
        const r0 = Math.max(Math.abs(ox), Math.abs(oy)) / (S / 2);
        const k = r0 > 0.02 ? 1 / r0 : 0;
        const ux = r0 > 0.02 ? ox * k / (S / 2) : p.dx, uy = r0 > 0.02 ? oy * k / (S / 2) : p.dy;
        const r1 = r0 + it.part * (0.97 + 0.06 * depth - r0) * 0.92;
        x = S / 2 + ux * r1 * S / 2; y = S / 2 + uy * r1 * S / 2;
        if (p.ph / (Math.PI * 2) < it.part * 0.5) continue;   // the cloud thins as it parts
      }
      x += (p.dx * spread * depth) + Math.sin(t / 900 + p.ph) * 1.6 * dpr * Math.max(0, d - REST);
      y += (p.dy * spread * depth) + Math.cos(t / 1100 + p.ph) * 1.6 * dpr * Math.max(0, d - REST);
      const ax = x - cxp, ay = y - cyp, dist = Math.hypot(ax, ay) || 1;
      const push = d * d * Math.max(0, 1 - dist / (S * 0.5)) * S * 0.07;
      x += (ax / dist) * push; y += (ay / dist) * push;
      const shade = logo ? 1 : 0.82 + 0.3 * (p.z + 1) / 2;
      ctx.fillStyle = `rgb(${Math.min(255, p.r * shade) | 0},${Math.min(255, p.g * shade) | 0},${Math.min(255, p.b * shade) | 0})`;
      const s = dot * depth * (1 - 0.3 * it.part);
      ctx.fillRect(x - s / 2, y - s / 2, s, s);
    }
  };

  const tick = (t) => {
    let any = false;
    for (const it of items) {
      // target from proximity (fine pointers), plus any touch burst
      const goal = Math.max(it.target, it.burst, REST);
      it.burst *= 0.9;
      const partGoal = it.tile.classList.contains('is-active') && !still.matches ? 1 : 0;
      it.part = Math.abs(partGoal - it.part) < 0.003 ? partGoal : it.part + (partGoal - it.part) * 0.16;
      const settled = Math.abs(goal - it.d) < 0.003 && goal === REST && it.part === partGoal && (partGoal === 0);
      const held = it.part === 1 && partGoal === 1 && Math.abs(goal - it.d) < 0.003;   // fully parted, nothing else moving
      it.d = Math.abs(goal - it.d) < 0.003 ? goal : it.d + (goal - it.d) * 0.14;
      if (!prepare(it)) continue;                  // artwork not loaded yet: redrawn on its load event
      if (!it.tile.classList.contains('is-cloud')) it.tile.classList.add('is-cloud');
      if (it.drawn && (settled || held)) continue;   // still cloud already on screen
      draw(it, settled || held ? 0 : t);
      it.drawn = settled || held;
      if (!settled && !held) any = true;
    }
    running = any;
    if (any) requestAnimationFrame(tick);
  };
  const kick = () => { if (!running && !broken) { running = true; requestAnimationFrame(tick); } };

  const updateTargets = () => {
    for (const it of items) {
      const r = it.tile.getBoundingClientRect();
      if (r.bottom < -RANGE || r.top > innerHeight + RANGE) { it.target = 0; continue; }
      const dx = Math.max(r.left - mx, 0, mx - r.right);
      const dy = Math.max(r.top - my, 0, my - r.bottom);
      const dist = Math.hypot(dx, dy);
      it.target = dist >= RANGE ? 0 : Math.pow(1 - dist / RANGE, 1.5);
    }
    kick();
  };

  document.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse' || !finePointer.matches || still.matches) return;
    mx = e.clientX; my = e.clientY;
    updateTargets();
  }, { passive: true });
  document.addEventListener('pointerleave', () => { mx = my = -1e4; updateTargets(); });
  window.addEventListener('scroll', () => { if (mx > -1e4) updateTargets(); }, { passive: true });

  // touch: a brief scatter as the tile is tapped
  items.forEach((it) => {
    it.tile.addEventListener('pointerdown', (e) => {
      if (e.pointerType === 'mouse' || still.matches) return;
      it.burst = 0.7; kick();
    });
  });

  // theme changes swap the artwork, so re-sample
  const reset = () => { items.forEach((it) => { it.pts = null; it.drawn = false; }); kick(); };
  new MutationObserver(reset).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', reset);
  window.addEventListener('resize', reset);
  kick();                       // draw every tile's resting cloud on load
  window.addEventListener('load', reset);
})();

// "Worked with" carousel: a slow, continuous strip of logos. The list is
// repeated (hidden from screen readers) so it loops seamlessly. It pauses on
// hover or focus; with reduced motion it is a static row.
(() => {
  const box = document.querySelector('.clients');
  if (!box) return;
  const track = box.querySelector('.clients__track');
  const originals = [...track.children];
  for (let r = 0; r < 3; r++) originals.forEach((li) => {
    const c = li.cloneNode(true);
    c.setAttribute('aria-hidden', 'true');
    const im = c.querySelector('img'); if (im) im.alt = '';
    const tx = c.querySelector('[role="img"]'); if (tx) { tx.removeAttribute('role'); tx.removeAttribute('aria-label'); }
    track.appendChild(c);
  });
  box.style.setProperty('--sets', 4);
})();

// Case-study section list: highlight the section being read.
(() => {
  const links = [...document.querySelectorAll('.cs-toc a')];
  if (!links.length || !('IntersectionObserver' in window)) return;
  const byId = new Map(links.map((a) => [a.getAttribute('href').slice(1), a]));
  const set = (id) => links.forEach((a) => {
    const on = a === byId.get(id);
    a.classList.toggle('is-current', on);
    if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
  });
  set(links[0].getAttribute('href').slice(1));
  const io = new IntersectionObserver((entries) => {
    const vis = entries.filter((e) => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
    if (vis.length) set(vis[0].target.id);
  }, { rootMargin: '-30% 0px -60% 0px' });
  byId.forEach((_, id) => { const s = document.getElementById(id); if (s) io.observe(s); });
})();
