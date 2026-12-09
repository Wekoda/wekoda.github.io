/* Portfólio Paulo Machado: interações */
(() => {
  const d = document, root = d.documentElement;
  const $ = (s, c = d) => c.querySelector(s);
  const $$ = (s, c = d) => [...c.querySelectorAll(s)];
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fino = matchMedia('(pointer: fine)').matches;
  const css = (n) => getComputedStyle(root).getPropertyValue(n).trim();

  /* ---------- divisão de palavras para revelar títulos ---------- */
  function dividir(el) {
    const alvo = el;
    let i = 0;
    const percorrer = (no) => {
      [...no.childNodes].forEach((c) => {
        if (c.nodeType === 3) {
          const partes = c.textContent.split(/(\s+)/);
          const frag = d.createDocumentFragment();
          partes.forEach((p) => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(d.createTextNode(' ')); return; }
            const w = d.createElement('span'); w.className = 'pal';
            const s = d.createElement('span'); s.textContent = p; s.style.setProperty('--i', i++);
            w.appendChild(s); frag.appendChild(w);
          });
          c.replaceWith(frag);
        } else if (c.nodeType === 1 && !c.classList.contains('pal') && !c.classList.contains('ponto')) {
          percorrer(c);
        }
      });
    };
    percorrer(alvo);
  }
  $$('[data-split]').forEach(dividir);

  /* ---------- idioma ---------- */
  const textos = $$('[data-t]');
  textos.forEach((e) => { e.dataset.pt = e.textContent; });
  const attrs = $$('[data-ta]');
  attrs.forEach((e) => { e.dataset.taPt = e.getAttribute(e.dataset.ta); });
  function idioma(l) {
    textos.forEach((e) => {
      const novo = l === 'pt' ? e.dataset.pt : (e.dataset[l] || e.dataset.pt);
      if (e.textContent === novo && !e.querySelector('.pal')) return;
      e.textContent = novo;
      const sp = e.closest('[data-split]');
      if (sp) { dividir(e); }
    });
    attrs.forEach((e) => {
      const k = 'ta' + l[0].toUpperCase() + l.slice(1);
      e.setAttribute(e.dataset.ta, l === 'pt' ? e.dataset.taPt : (e.dataset[k] || e.dataset.taPt));
    });
    root.lang = { pt: 'pt-BR', en: 'en', es: 'es' }[l];
    $$('[data-lang]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
    try { localStorage.setItem('pm-lang', l); } catch (e) {}
  }
  $$('[data-lang]').forEach((b) => b.addEventListener('click', () => idioma(b.dataset.lang)));
  const lInicial = root.dataset.langPending;
  if (lInicial) { idioma(lInicial); delete root.dataset.langPending; }

  /* ---------- tema ---------- */
  const corMeta = $('meta[name="theme-color"]');
  const ajustaMeta = () => corMeta && corMeta.setAttribute('content', root.dataset.tema === 'claro' ? '#f2f1ec' : '#0b0d10');
  ajustaMeta();
  $$('[data-tema-btn]').forEach((b) => b.addEventListener('click', () => {
    const novo = root.dataset.tema === 'claro' ? 'escuro' : 'claro';
    const trocar = () => { root.dataset.tema = novo; ajustaMeta(); try { localStorage.setItem('pm-tema', novo); } catch (e) {} };
    if (d.startViewTransition && !calmo) d.startViewTransition(trocar); else trocar();
  }));

  /* ---------- revelar ao rolar ---------- */
  const io = new IntersectionObserver((ents) => {
    ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('vis'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  $$('[data-rev], [data-split], .idi').forEach((e) => io.observe(e));

  /* ---------- contadores ---------- */
  const ioN = new IntersectionObserver((ents) => {
    ents.forEach((en) => {
      if (!en.isIntersecting) return;
      ioN.unobserve(en.target);
      const fim = +en.target.dataset.contar, t0 = performance.now(), dur = calmo ? 1 : 1600;
      const passo = (t) => {
        const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
        en.target.textContent = String(Math.round(fim * e)).padStart(2, '0');
        if (p < 1) requestAnimationFrame(passo);
      };
      requestAnimationFrame(passo);
    });
  }, { threshold: 0.6 });
  $$('[data-contar]').forEach((e) => ioN.observe(e));

  /* ---------- cabeçalho ---------- */
  const topo = $('[data-topo]');
  let yAnt = 0;
  const menuAberto = () => $('[data-menu]')?.getAttribute('aria-expanded') === 'true';
  function aoRolar() {
    const y = scrollY;
    topo.classList.toggle('solido', y > 20);
    topo.classList.toggle('some', y > 400 && y > yAnt + 4 && !menuAberto());
    if (y < yAnt - 4) topo.classList.remove('some');
    yAnt = y;
  }

  /* ---------- menu móvel ---------- */
  const mb = $('[data-menu]'), mp = $('[data-menu-painel]');
  mb?.addEventListener('click', () => {
    const ab = !menuAberto();
    mb.setAttribute('aria-expanded', String(ab));
    mp.hidden = !ab;
    d.body.style.overflow = ab ? 'hidden' : '';
  });

  /* ---------- cursor de coordenadas ---------- */
  const cur = $('.cursor');
  if (fino && cur && !calmo) {
    cur.classList.add('on');
    const xy = $('.cursor-xy');
    addEventListener('pointermove', (e) => {
      cur.style.setProperty('--cx', e.clientX + 'px');
      cur.style.setProperty('--cy', e.clientY + 'px');
      xy.textContent = `x ${String(Math.round(e.clientX)).padStart(4, '0')} · y ${String(Math.round(e.clientY + scrollY)).padStart(5, '0')}`;
      cur.classList.toggle('alvo', !!e.target.closest('a, button'));
    }, { passive: true });
    d.addEventListener('pointerleave', () => cur.style.setProperty('--cx', '-20px'));
  }

  /* ---------- transição entre páginas ---------- */
  const cortina = $('.cortina');
  if (sessionStorage.getItem('pm-cortina') && !calmo) {
    cortina.classList.add('entra');
    sessionStorage.removeItem('pm-cortina');
  }
  d.addEventListener('click', (e) => {
    const a = e.target.closest('a');
    if (!a || calmo || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank' || a.hasAttribute('download')) return;
    const href = a.getAttribute('href');
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || /^https?:/.test(href)) return;
    e.preventDefault();
    cortina.classList.remove('entra'); cortina.classList.add('sai');
    sessionStorage.setItem('pm-cortina', '1');
    setTimeout(() => { location.href = a.href; }, 420);
  });
  addEventListener('pageshow', (e) => { if (e.persisted) cortina.classList.remove('sai'); });
  $('[data-topo-link]')?.addEventListener('click', (e) => { e.preventDefault(); scrollTo({ top: 0, behavior: calmo ? 'auto' : 'smooth' }); });

  /* ---------- dispersão interativa do hero ---------- */
  function dispersao(cv, opts = {}) {
    const ctx = cv.getContext('2d');
    let W, H, dpr, pts = [], mx = -9999, my = -9999, ativo = true;
    const N = opts.n || 150;
    const leitura = { eq: $('[data-eq]'), r2: $('[data-r2]'), n: $('[data-n]') };
    function criar() {
      dpr = Math.min(devicePixelRatio || 1, 2);
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      pts = [];
      const n = W < 700 ? Math.round(N * 0.55) : N;
      for (let i = 0; i < n; i++) {
        const x = Math.random();
        const y = 0.78 - x * 0.5 + (Math.random() - 0.5) * 0.34 * (0.6 + Math.random());
        pts.push({ bx: x, by: y, x: x * W, y: y * H, vx: 0, vy: 0, f: Math.random() * Math.PI * 2, s: 1.4 + Math.random() * 2.2 });
      }
      if (opts.outlier) pts.push({ bx: 0.82, by: 0.18, x: 0.82 * W, y: 0.18 * H, vx: 0, vy: 0, f: 0, s: 7, out: true });
    }
    criar();
    addEventListener('resize', () => { clearTimeout(cv._t); cv._t = setTimeout(criar, 150); });
    const alvoMouse = opts.area || cv.parentElement;
    alvoMouse.addEventListener('pointermove', (e) => { const r = cv.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; }, { passive: true });
    alvoMouse.addEventListener('pointerleave', () => { mx = my = -9999; });
    new IntersectionObserver(([en]) => { ativo = en.isIntersecting; if (ativo) requestAnimationFrame(quadro); }).observe(cv);
    let t = 0, eqCache = '';
    function quadro() {
      if (!ativo) return;
      t += 0.006;
      ctx.clearRect(0, 0, W, H);
      const cPt = css('--pt'), cAcc = css('--acc-t'), cRuim = css('--ruim'), cLinha = css('--linha');
      // grade
      ctx.strokeStyle = cLinha; ctx.lineWidth = 1;
      const passo = W < 700 ? 60 : 90;
      ctx.beginPath();
      for (let x = (W % passo) / 2; x < W; x += passo) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
      for (let y = (H % passo) / 2; y < H; y += passo) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
      ctx.stroke();
      let sx = 0, sy = 0, sxx = 0, sxy = 0, n = 0;
      for (const p of pts) {
        const ox = p.bx * W + Math.sin(t * 2 + p.f) * 6, oy = p.by * H + Math.cos(t * 1.6 + p.f) * 6;
        const dx = p.x - mx, dy = p.y - my, dist = Math.hypot(dx, dy), raio = 170;
        if (dist < raio && !calmo) { const f = (1 - dist / raio) * 2.4; p.vx += (dx / (dist || 1)) * f; p.vy += (dy / (dist || 1)) * f; }
        p.vx += (ox - p.x) * 0.03; p.vy += (oy - p.y) * 0.03;
        p.vx *= 0.86; p.vy *= 0.86;
        p.x += p.vx; p.y += p.vy;
        const perto = dist < raio;
        ctx.fillStyle = p.out ? cRuim : (perto ? cAcc : cPt);
        ctx.beginPath(); ctx.arc(p.x, p.y, p.out ? p.s + Math.sin(t * 8) * 1.5 : (perto ? p.s + 1 : p.s), 0, Math.PI * 2); ctx.fill();
        if (!p.out) { sx += p.x; sy += p.y; sxx += p.x * p.x; sxy += p.x * p.y; n++; }
      }
      // regressão ao vivo
      const b = (n * sxy - sx * sy) / (n * sxx - sx * sx), a = (sy - b * sx) / n;
      let ssr = 0, sst = 0; const my_ = sy / n;
      for (const p of pts) { if (p.out) continue; const yh = a + b * p.x; ssr += (p.y - yh) ** 2; sst += (p.y - my_) ** 2; }
      const r2 = 1 - ssr / sst;
      ctx.strokeStyle = cAcc; ctx.lineWidth = 1.5; ctx.setLineDash([6, 6]);
      ctx.beginPath(); ctx.moveTo(0, a); ctx.lineTo(W, a + b * W); ctx.stroke(); ctx.setLineDash([]);
      if (leitura.eq) {
        const eq = `y = ${(-b).toFixed(2)}x + ${((H - a) / H * 10).toFixed(2)}`;
        if (eq !== eqCache) { leitura.eq.textContent = eq; leitura.r2.textContent = `R² ${r2.toFixed(3)}`; leitura.n.textContent = `n = ${n}`; eqCache = eq; }
      }
      if (!calmo) requestAnimationFrame(quadro);
    }
    requestAnimationFrame(quadro);
  }
  const foto = $('[data-foto]'), heroEl = $('[data-hero]');
  if (foto && fino && !calmo) heroEl.addEventListener('pointermove', (e) => {
    foto.style.setProperty('--fx', ((e.clientX / innerWidth) - 0.5) * -18 + 'px');
    foto.style.setProperty('--fy', ((e.clientY / innerHeight) - 0.5) * -10 + 'px');
  });
  const cvH = $('[data-dispersao]');
  if (cvH) dispersao(cvH, { area: $('[data-hero]') });
  const cvO = $('[data-outlier]');
  if (cvO) dispersao(cvO, { n: 110, outlier: true, area: d.body });

  /* ---------- radar da versatilidade ---------- */
  const radar = $('[data-radar]');
  if (radar) {
    const vals = JSON.parse(radar.dataset.radar), k = vals.length, R = 100;
    const ang = (i) => -Math.PI / 2 + (i * 2 * Math.PI) / k;
    const ponto = (i, v) => [Math.cos(ang(i)) * R * v / 100, Math.sin(ang(i)) * R * v / 100];
    const g = $('.radar-grade', radar), gp = $('.radar-pts', radar), area = $('.radar-area', radar);
    const ns = 'http://www.w3.org/2000/svg';
    [25, 50, 75, 100].forEach((v) => {
      const pg = d.createElementNS(ns, 'polygon');
      pg.setAttribute('points', vals.map((_, i) => ponto(i, v).join(',')).join(' '));
      g.appendChild(pg);
    });
    vals.forEach((_, i) => {
      const l = d.createElementNS(ns, 'line'); const [x, y] = ponto(i, 100);
      l.setAttribute('x1', 0); l.setAttribute('y1', 0); l.setAttribute('x2', x); l.setAttribute('y2', y); g.appendChild(l);
      const c = d.createElementNS(ns, 'circle'); c.setAttribute('r', 4); gp.appendChild(c);
    });
    const circs = $$('circle', gp), rots = $$('.radar-r', radar), frentes = $$('[data-frente]');
    function desenha(ate) {
      const vs = vals.map((v, i) => (i <= ate ? v : 8));
      area.setAttribute('points', vs.map((v, i) => ponto(i, v).join(',')).join(' '));
      circs.forEach((c, i) => { const [x, y] = ponto(i, vs[i]); c.setAttribute('cx', x); c.setAttribute('cy', y); c.classList.toggle('on', i === ate); });
      rots.forEach((r, i) => r.classList.toggle('on', i <= ate));
      frentes.forEach((f, i) => f.classList.toggle('on', i === ate));
    }
    if (matchMedia('(max-width: 900px)').matches) { desenha(k - 1); frentes.forEach((f) => f.classList.add('on')); circs.forEach((c) => c.classList.add('on')); } else {
    desenha(-1);
    const ioF = new IntersectionObserver((ents) => {
      ents.forEach((en) => { if (en.isIntersecting) desenha(+en.target.dataset.frente); });
    }, { rootMargin: '-45% 0px -45% 0px' });
    frentes.forEach((f) => ioF.observe(f));
    }
  }

  /* ---------- galeria horizontal ---------- */
  const gal = $('[data-galeria]'), tri = $('[data-trilho]');
  let galMax = 0;
  function medeGal() {
    if (!gal) return;
    const n = tri.children.length;
    gal.style.setProperty('--n', Math.max(3, n * 0.8));
    galMax = Math.max(0, tri.scrollWidth - innerWidth);
  }
  function rolaGal() {
    if (!gal || calmo) return;
    const r = gal.getBoundingClientRect();
    const total = r.height - innerHeight;
    const p = Math.min(1, Math.max(0, -r.top / total));
    tri.style.transform = `translate3d(${-p * galMax}px,0,0)`;
    const n = tri.children.length, atual = Math.min(n, 1 + Math.floor(p * (n - 0.001)));
    $('[data-gal-n]').textContent = String(atual).padStart(2, '0');
    $('[data-gal-barra]').style.setProperty('--p', p);
  }
  medeGal(); addEventListener('resize', () => { medeGal(); rolaGal(); });
  addEventListener('load', () => { medeGal(); rolaGal(); });

  /* ---------- linha vertical da trajetória ---------- */
  const lv = $('[data-linha-v]');
  function rolaLinha() {
    if (!lv) return;
    const r = lv.getBoundingClientRect();
    const p = Math.min(1, Math.max(0, (innerHeight * 0.6 - r.top) / r.height));
    lv.style.setProperty('--p', p);
  }

  let pend = false;
  addEventListener('scroll', () => {
    if (pend) return; pend = true;
    requestAnimationFrame(() => { aoRolar(); rolaGal(); rolaLinha(); pend = false; });
  }, { passive: true });
  aoRolar(); rolaGal(); rolaLinha();

  /* ---------- inclinação 3D nos cartões ---------- */
  if (fino && !calmo) {
    $$('[data-tilt]').forEach((c) => {
      c.addEventListener('pointermove', (e) => {
        const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        c.style.transform = `perspective(900px) rotateX(${(0.5 - y) * 9}deg) rotateY(${(x - 0.5) * 11}deg) translateZ(0)`;
        c.style.setProperty('--mx', x * 100 + '%'); c.style.setProperty('--my', y * 100 + '%');
      });
      c.addEventListener('pointerleave', () => { c.style.transform = ''; });
    });
  }

  /* ---------- filtros ---------- */
  $$('[data-filtros]').forEach((grupo) => {
    const grade = grupo.parentElement.querySelector('[data-grade]');
    const itens = [...grade.children];
    const chave = grupo.dataset.filtros === 'cert' ? 'inst' : 'tipo';
    const vazio = $('[data-vazio]');
    grupo.addEventListener('click', (e) => {
      const b = e.target.closest('[data-filtro]'); if (!b) return;
      $$('[data-filtro]', grupo).forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      const f = b.dataset.filtro; let vis = 0;
      itens.forEach((it, i) => {
        const ok = f === '*' || it.dataset[chave] === f;
        it.classList.toggle('filtrado', !ok);
        if (ok) { vis++; it.classList.remove('vis'); it.style.setProperty('--d', (vis - 1) * 50 + 'ms'); requestAnimationFrame(() => requestAnimationFrame(() => it.classList.add('vis'))); }
      });
      if (vazio) vazio.hidden = vis > 0;
      const pn = $('[data-pasta-nome]'), pc = $('[data-pasta-n]');
      if (pn) { const nome = b.querySelector('.pasta-nome'); pn.textContent = nome ? nome.textContent : ''; pc.textContent = vis; }
      $$('.tl-ponto').forEach((p) => p.classList.toggle('apagado', f !== '*' && !p.dataset.inst.split(' ').includes(f)));
    });
  });
  $$('.tl-ponto').forEach((p) => p.addEventListener('click', (e) => {
    const alvo = $(p.getAttribute('href')); if (!alvo) return;
    e.preventDefault(); e.stopPropagation();
    alvo.scrollIntoView({ behavior: calmo ? 'auto' : 'smooth', block: 'center' });
    alvo.animate([{ outline: '2px solid transparent' }, { outline: '2px solid ' + css('--acc-t') }, { outline: '2px solid transparent' }], { duration: 1600, delay: 400 });
  }));

  /* ---------- visor de certificado ---------- */
  const visor = $('[data-visor]');
  $$('[data-abrir]').forEach((b) => b.addEventListener('click', () => {
    if (!visor) return;
    const img = $('img', visor); img.src = b.dataset.abrir; img.alt = 'Certificado ' + b.dataset.alt;
    visor.showModal();
  }));
  visor?.addEventListener('click', (e) => { if (e.target === visor) visor.close(); });

  /* ---------- copiar e-mail ---------- */
  $$('[data-copiar]').forEach((b) => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(b.dataset.copiar); } catch (e) { location.href = 'mailto:' + b.dataset.copiar; return; }
    const rot = $('[data-copiar-rot]', b), ok = $('[data-copiar-ok]', b);
    rot.hidden = true; ok.hidden = false;
    setTimeout(() => { rot.hidden = false; ok.hidden = true; }, 1800);
  }));
})();
