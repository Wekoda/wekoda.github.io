"""Gera as páginas HTML do portfólio a partir de tools/data.py.

Uso: python3 tools/build.py
"""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from data import (CERTS, EXPERIENCIA, FERRAMENTAS, FRENTES, IDIOMAS, NUMEROS, PROJETOS,  # noqa: E402
                  SITE, TIPOS, TRAJETORIA, UI)

ROOT = os.path.join(os.path.dirname(__file__), "..")
VERSAO = "2"


def esc(s):
    return html.escape(str(s), quote=True)


def t(x, tag="span", cls=""):
    """Texto traduzível. Lista [pt, en, es] vira <span data-en data-es>pt</span>."""
    c = f' class="{cls}"' if cls else ""
    if isinstance(x, (list, tuple)):
        pt, en, es = x
        return f'<{tag}{c} data-t data-en="{esc(en)}" data-es="{esc(es)}">{esc(pt)}</{tag}>'
    return f"<{tag}{c}>{esc(x)}</{tag}>" if cls else esc(x)


def u(key, **kw):
    return t(UI[key], **kw)


def ta(attr, x):
    """Atributo traduzível (aria-label, title)."""
    pt, en, es = x
    return f'{attr}="{esc(pt)}" data-ta="{attr}" data-ta-en="{esc(en)}" data-ta-es="{esc(es)}"'


def pt(x):
    return x[0] if isinstance(x, (list, tuple)) else x


ICON = {
    "seta": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "externo": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "sol": '<svg viewBox="0 0 24 24" aria-hidden="true" class="i-sol"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "lua": '<svg viewBox="0 0 24 24" aria-hidden="true" class="i-lua"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    "github": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.04 1.53 1.04.9 1.53 2.36 1.09 2.93.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.3 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.75h4v11H3v-11Zm6.5 0h3.8v1.5h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1v5.45h-4v-4.83c0-1.15-.02-2.64-1.6-2.64-1.61 0-1.86 1.26-1.86 2.56v4.91h-4v-11Z"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a9.9 9.9 0 0 0-8.5 15l-1.4 5 5.1-1.3A10 10 0 1 0 12 2Zm5.8 14.1c-.24.68-1.4 1.3-1.94 1.36-.5.06-1.13.09-1.82-.11a16.6 16.6 0 0 1-1.65-.61 12.9 12.9 0 0 1-4.94-4.37c-.61-.81-1.3-2.05-1.3-3.4 0-1.35.7-2 .95-2.28.25-.27.55-.34.73-.34h.52c.17 0 .4-.06.62.47.24.56.8 1.93.87 2.07.07.14.12.3.02.48-.09.18-.14.3-.28.46-.14.16-.29.36-.41.48-.14.14-.28.29-.12.56.16.27.71 1.17 1.53 1.9 1.05.94 1.94 1.23 2.21 1.37.27.14.43.12.59-.07.16-.18.68-.8.86-1.07.18-.27.36-.23.61-.14.25.09 1.6.75 1.87.89.27.14.46.2.52.32.07.11.07.66-.17 1.33Z"/></svg>',
    "email": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m4 7 8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 3v5h5M12 11v6M9.5 14.5 12 17l2.5-2.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "pasta": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6.5A1.5 1.5 0 0 1 4.5 5h4l2 2h9A1.5 1.5 0 0 1 21 8.5v9a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

PAGINAS = [
    ("index.html", "nav_inicio"),
    ("formacao.html", "nav_formacao"),
    ("projetos.html", "nav_projetos"),
    ("trajetoria.html", "nav_trajetoria"),
    ("contato.html", "nav_contato"),
]


def cabecalho(atual):
    links = []
    for i, (href, key) in enumerate(PAGINAS):
        cur = ' aria-current="page"' if href == atual else ""
        links.append(f'<a href="{href}"{cur}><span class="nav-n">0{i}</span>{u(key)}</a>')
    nav = "".join(links)
    return f"""
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo" data-topo>
  <a class="marca" href="index.html" aria-label="Paulo Machado, início">
    <span class="marca-pm" aria-hidden="true">PM</span>
    <span class="marca-txt"><strong>Paulo Machado</strong>{u("cargo", cls="marca-sub")}</span>
  </a>
  <nav class="nav" aria-label="Principal">{nav}</nav>
  <div class="ctrl">
    <div class="idiomas" role="group" {ta("aria-label", UI["idioma"])}>
      <button type="button" data-lang="pt" aria-pressed="true">PT</button>
      <button type="button" data-lang="en" aria-pressed="false">EN</button>
      <button type="button" data-lang="es" aria-pressed="false">ES</button>
    </div>
    <button type="button" class="tema" data-tema-btn {ta("aria-label", UI["tema"])}>{ICON["sol"]}{ICON["lua"]}</button>
    <button type="button" class="menu-btn" data-menu aria-expanded="false" {ta("aria-label", UI["menu"])}><span></span><span></span></button>
  </div>
</header>
<div class="menu-mobile" data-menu-painel hidden>
  <nav aria-label="Menu">{nav}</nav>
</div>"""


def rodape():
    return f"""
<footer class="rodape">
  <div class="rodape-linha">
    <span class="mono">© 2026 Paulo Machado</span>
    <span class="mono">{u("rodape")}</span>
    <div class="rodape-redes">
      <a href="{SITE["linkedin"]}" target="_blank" rel="noopener" aria-label="LinkedIn">{ICON["linkedin"]}</a>
      <a href="{SITE["github"]}" target="_blank" rel="noopener" aria-label="GitHub">{ICON["github"]}</a>
      <a href="mailto:{SITE["email"]}" aria-label="E-mail">{ICON["email"]}</a>
    </div>
    <a href="#topo" class="mono rodape-topo" data-topo-link>{u("voltar_topo")} ↑</a>
  </div>
</footer>"""


def pagina(arquivo, titulo, descricao, corpo, classe=""):
    canon = SITE["url"] + ("" if arquivo == "index.html" else arquivo)
    return f"""<!DOCTYPE html>
<html lang="pt-BR" data-tema="escuro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descricao)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descricao)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE["url"]}assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B0D10">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/funnel-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/funnel-sans.woff2" as="font" type="font/woff2" crossorigin>
<script>(function(){{try{{var t=localStorage.getItem('pm-tema');if(!t)t=matchMedia('(prefers-color-scheme: light)').matches?'claro':'escuro';document.documentElement.dataset.tema=t;var l=localStorage.getItem('pm-lang');if(l&&l!=='pt')document.documentElement.dataset.langPending=l;}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="assets/css/site.css?v={VERSAO}">
</head>
<body class="{classe}" id="topo">
<div class="grao" aria-hidden="true"></div>
<div class="cursor" aria-hidden="true"><span class="cursor-x"></span><span class="cursor-y"></span><span class="cursor-xy mono"></span></div>
<div class="cortina" aria-hidden="true"></div>
{cabecalho(arquivo)}
<main id="conteudo">
{corpo}
</main>
{rodape()}
<script src="assets/js/site.js?v={VERSAO}" defer></script>
</body>
</html>
"""


# ---------- blocos ----------

def selo(c, grande=False):
    a, b = c["selo"]
    return f"""<div class="selo{' selo-g' if grande else ''}" aria-hidden="true">
  <svg viewBox="0 0 200 200"><defs><path id="c-{c['id']}" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs>
  <circle cx="100" cy="100" r="96" class="selo-aro"/><circle cx="100" cy="100" r="62" class="selo-in"/>
  <text class="selo-roda"><textPath href="#c-{c['id']}">{esc(c['inst'])} · {esc(c['quando'][0])} · {esc(c['inst'])} · {esc(c['quando'][0])} ·</textPath></text>
  </svg>
  <span class="selo-a">{esc(a)}</span><span class="selo-b mono">{esc(b)}</span>
</div>"""


def arte_cert(c, grande=False):
    if c.get("img"):
        return f'<img class="badge-img" src="{c["img"]}" alt="Badge {esc(c["nome"])}" loading="lazy" width="560" height="600">'
    return selo(c, grande)


def cartao_cert(c, i, mini=False):
    acoes = []
    if c.get("link"):
        acoes.append(f'<a class="lnk" href="{c["link"]}" target="_blank" rel="noopener">{u("verificar")} {ICON["externo"]}</a>')
    if c.get("img_cert"):
        acoes.append(f'<button type="button" class="lnk" data-abrir="{c["img_cert"]}" data-alt="{esc(c["nome"])}">{u("ver_certificado")} {ICON["seta"]}</button>')
    princ = f'<span class="tag tag-acc">{u("principal")}</span>' if c.get("principal") else ""
    return f"""<article class="cert{' cert-mini' if mini else ''}" data-tilt data-inst="{esc(c['inst'].split(' ')[0].lower())}" data-rev style="--d:{i * 70}ms">
  <div class="cert-arte">{arte_cert(c)}<span class="cert-brilho" aria-hidden="true"></span></div>
  <div class="cert-info">
    <p class="mono cert-meta"><span>{esc(c['inst'])}</span><span>{t(c['quando'])}</span></p>
    <h3>{esc(c['nome'])}</h3>
    <p class="cert-tipo">{t(c['tipo'])}</p>
    {princ}
    <div class="cert-acoes">{''.join(acoes)}</div>
  </div>
</article>"""


def tela(p, classe=""):
    """Moldura de navegador com print."""
    host = p.get("link", p.get("repo", "")).replace("https://", "").rstrip("/")
    return f"""<div class="tela {classe}" style="--cor:{p.get('cor', 'var(--acc)')}">
  <div class="tela-barra" aria-hidden="true"><i></i><i></i><i></i><span class="mono">{esc(host)}</span></div>
  <img src="{p['img']}" alt="Tela do projeto {esc(pt(p['nome']))}" loading="lazy" width="1440" height="900">
</div>"""


def ext(nome):
    if nome.endswith("/"):
        return "pasta"
    return nome.rsplit(".", 1)[-1] if "." in nome else "arq"


def arte_proj(p):
    if p["tipo"] in ("web", "app"):
        return tela(p)
    if p.get("arquivos"):
        repo = p["repo"].rsplit("/", 1)[-1]
        itens = "".join(f'<li data-ext="{esc(ext(a))}">{esc(a.rstrip("/"))}</li>' for a in p["arquivos"])
        return (f'<div class="arq"><div class="arq-barra">{ICON["pasta"]}<span>Wekoda / {esc(repo)}</span></div>'
                f'<ul>{itens}</ul><span class="arq-cursor">$ git clone</span></div>')
    return f'<div class="grafico"><img src="{p["img"]}" alt="Gráfico do projeto {esc(pt(p["nome"]))}" loading="lazy"></div>'


def cartao_proj(p, i):
    nome = t(p["nome"])
    metr = ""
    if p.get("metrica"):
        metr = f'<span class="metr"><span class="mono">{esc(p["metrica"][0])}</span><strong>{esc(p["metrica"][1])}</strong></span>'
    stack = "".join(f"<li>{esc(s)}</li>" for s in p["stack"])
    links = []
    if p.get("link"):
        links.append(f'<a class="lnk" href="{p["link"]}" target="_blank" rel="noopener">{u("ver_site")} {ICON["externo"]}</a>')
    if p.get("repo"):
        links.append(f'<a class="lnk" href="{p["repo"]}" target="_blank" rel="noopener">{ICON["github"]} {u("ver_codigo")}</a>')
    web = p["tipo"] in ("web", "app")
    arte = arte_proj(p)
    return f"""<article class="proj proj-{p['tipo']}{' proj-web' if web else ''}" data-tipo="{p['tipo']}" data-rev style="--d:{(i % 6) * 60}ms">
  <div class="proj-arte">{arte}{metr}</div>
  <div class="proj-info">
    <p class="mono proj-tipo">{t(TIPOS[p['tipo']])}</p>
    <h3>{nome}</h3>
    <p class="proj-linha">{t(p['linha'])}</p>
    <ul class="stack">{stack}</ul>
    <div class="proj-links">{''.join(links)}</div>
  </div>
</article>"""


def cab_pagina(kicker, titulo, sub, extra=""):
    return f"""<section class="pcab">
  <p class="mono kicker" data-rev>{kicker}</p>
  <h1 class="pcab-t" data-split>{u(titulo)}</h1>
  <p class="pcab-sub" data-rev style="--d:200ms">{u(sub)}</p>
  {extra}
</section>"""


# ---------- páginas ----------

def p_inicio():
    reais = {"num_certs": len(CERTS), "num_proj": len(PROJETOS),
             "num_web": sum(1 for p in PROJETOS if p["tipo"] in ("web", "app"))}
    for n in NUMEROS:
        n["valor"] = reais.get(n["rotulo"], n["valor"])
    nums = "".join(
        f'<div class="num" data-rev style="--d:{i * 80}ms"><strong data-contar="{n["valor"]}">0</strong>{u(n["rotulo"])}</div>'
        for i, n in enumerate(NUMEROS))

    frentes = "".join(f"""<article class="frente" data-frente="{i}">
  <p class="mono frente-n">0{i + 1} / 0{len(FRENTES)}</p>
  <h3>{t(f['nome'])}</h3>
  <p>{t(f['linha'])}</p>
  <ul class="stack">{''.join(f'<li>' + t(x) + '</li>' for x in f['tags'])}</ul>
</article>""" for i, f in enumerate(FRENTES))
    radar_dados = json.dumps([f["nivel"] for f in FRENTES])
    radar_rotulos = "".join(
        f'<span class="radar-r radar-r{i}" data-eixo="{i}">{t(f["nome"])}</span>' for i, f in enumerate(FRENTES))

    certs = "".join(cartao_cert(c, i, mini=True) for i, c in enumerate([c for c in CERTS if c.get("destaque")]))

    sel = [p for p in PROJETOS if p.get("destaque")]
    slides = []
    for i, p in enumerate(sel):
        web = p["tipo"] in ("web", "app")
        arte = arte_proj(p)
        metr = f'<span class="metr"><span class="mono">{esc(p["metrica"][0])}</span><strong>{esc(p["metrica"][1])}</strong></span>' if p.get("metrica") else ""
        href = p.get("link") or p.get("repo")
        slides.append(f"""<a class="slide{' slide-web' if web else ''}" href="{href}" target="_blank" rel="noopener">
  <div class="slide-arte">{arte}{metr}</div>
  <div class="slide-info"><span class="mono">{i + 1:02d} · {t(TIPOS[p['tipo']])}</span><h3>{t(p['nome'])}</h3><span class="slide-seta">{ICON['externo']}</span></div>
</a>""")
    slides.append(f"""<a class="slide slide-fim" href="projetos.html"><span class="mono">+{len(PROJETOS) - len(sel)}</span><strong>{u("todos_projetos")}</strong>{ICON['seta']}</a>""")

    ferr = "".join(f"<span>{esc(f)}</span>" for f in FERRAMENTAS)

    X = EXPERIENCIA
    x_itens = "".join(f"<li>{t(i)}</li>" for i in X["itens"])
    x_stack = "".join(f"<li>{t(s)}</li>" for s in X["stack"])
    x_caso = "".join(f"""<div class="caso-p" data-rev style="--d:{i * 90}ms"><p class="mono caso-r"><b>0{i + 1}</b>{t(r)}</p><p>{t(txt)}</p></div>"""
                     for i, (r, txt) in enumerate(X["caso"]))

    corpo = f"""
<section class="hero" data-hero>
  <canvas class="hero-canvas" data-dispersao aria-hidden="true"></canvas>
  <div class="hero-leitura mono" aria-hidden="true"><span data-eq>y = 0.00x + 0.00</span><span data-r2>R² 0.00</span><span data-n>n = 0</span></div>
  <div class="hero-foto" data-foto aria-hidden="true">
    <span class="hero-foto-aro"></span>
    <img src="assets/img/paulo.webp" srcset="assets/img/paulo-sm.webp 560w, assets/img/paulo.webp 900w" sizes="(max-width: 700px) 70vw, 40vw" alt="" width="900" height="1365" fetchpriority="high">
    <span class="hero-foto-id mono">ID 0001 · Taubaté, SP</span>
  </div>
  <div class="hero-txt">
    <p class="mono kicker" data-rev>{u("hero_kicker")}</p>
    <h1 class="hero-nome" aria-label="Paulo Machado"><span class="linha" data-split>Paulo</span><span class="linha linha-2" data-split>Machado<em class="ponto" aria-hidden="true">.</em></span></h1>
    <div class="hero-rodape">
      <p class="hero-linha" data-rev style="--d:500ms">{u("hero_linha")}</p>
      <div class="botoes" data-rev style="--d:650ms">
        <a class="btn btn-acc" href="projetos.html">{u("ver_projetos")} {ICON["seta"]}</a>
        <a class="btn" href="contato.html">{u("falar")}</a>
      </div>
    </div>
  </div>
  <a class="rolar mono" href="#numeros" aria-hidden="true" tabindex="-1"><span></span>{u("rolar")}</a>
</section>

<section class="numeros" id="numeros">{nums}</section>

<section class="sec exp" id="experiencia">
  <div class="sec-cab">
    <div><p class="mono kicker" data-rev>{t(X["kicker"])}</p><h2 class="sec-t" data-split>{t(X["titulo"])}</h2></div>
    <div class="exp-links" data-rev>
      <a class="lnk" href="trajetoria.html">{u("nav_trajetoria")} {ICON["seta"]}</a>
      <a class="btn" href="{esc(SITE['cv'])}" download>{ICON["doc"]} {u("baixar_cv")}</a>
    </div>
  </div>
  <div class="exp-grade">
    <div class="exp-papel" data-rev>
      <p class="exp-cargo"><strong>{t(X["cargo"])}</strong><span class="mono">{esc(X["quando"])}</span></p>
      <p class="exp-resumo">{t(X["resumo"])}</p>
      <ul class="exp-itens">{x_itens}</ul>
      <ul class="stack">{x_stack}</ul>
    </div>
    <article class="caso" data-rev style="--d:120ms">
      <p class="mono kicker">{t(X["caso_k"])}</p>
      <h3 class="caso-t">{t(X["caso_t"])}</h3>
      <div class="caso-passos">{x_caso}</div>
      <p class="mono caso-nota">{t(X["nota"])}</p>
    </article>
  </div>
</section>

<section class="versatil" data-versatil>
  <div class="versatil-fixo">
    <p class="mono kicker">{u("versatil_k")}</p>
    <h2 class="sec-t">{u("versatil_t")}</h2>
    <div class="radar" data-radar='{radar_dados}'>
      <svg viewBox="-120 -120 240 240" aria-hidden="true">
        <g class="radar-grade"></g>
        <polygon class="radar-area" points="0,0 0,0 0,0 0,0"/>
        <g class="radar-pts"></g>
      </svg>
      {radar_rotulos}
    </div>
  </div>
  <div class="versatil-lista">{frentes}</div>
</section>

<section class="sec">
  <div class="sec-cab">
    <div><p class="mono kicker" data-rev>{u("badges_k")}</p><h2 class="sec-t" data-split>{u("badges_t")}</h2></div>
    <a class="lnk" href="formacao.html" data-rev>{u("todas_formacoes")} {ICON["seta"]}</a>
  </div>
  <div class="certs-dest">{certs}</div>
</section>

<section class="galeria" data-galeria>
  <div class="galeria-fixo">
    <div class="sec-cab galeria-cab">
      <div><p class="mono kicker">{u("selecionados_k")}</p><h2 class="sec-t">{u("selecionados_t")}</h2></div>
      <div class="galeria-prog mono"><span data-gal-n>01</span> / {len(slides):02d}<i><b data-gal-barra></b></i></div>
    </div>
    <div class="galeria-trilho" data-trilho>{''.join(slides)}</div>
  </div>
</section>

<section class="ferramentas" aria-label="Ferramentas">
  <p class="mono kicker">{u("ferramentas_k")}</p>
  <div class="marquee"><div class="marquee-in">{ferr}{ferr}</div></div>
  <div class="marquee marquee-inv" aria-hidden="true"><div class="marquee-in">{ferr}{ferr}</div></div>
</section>

<section class="cta">
  <h2 class="cta-t" data-split>{u("cta_t")}</h2>
  <div class="botoes" data-rev>
    <a class="btn btn-acc btn-g" href="contato.html">{u("falar")} {ICON["seta"]}</a>
    <a class="btn btn-g" href="{SITE["linkedin"]}" target="_blank" rel="noopener">{ICON["linkedin"]} LinkedIn</a>
  </div>
</section>
"""
    return pagina("index.html", "Paulo Machado · Analista de Dados", SITE["descricao"], corpo, "pg-inicio")


def p_formacao():
    # badges e formações principais primeiro; cursos complementares no fim
    ordem = sorted(CERTS, key=lambda c: (not c.get("extra"), c["data"]), reverse=True)
    insts = []
    for c in ordem:
        k = c["inst"].split(" ")[0]
        if k not in insts:
            insts.append(k)
    filtros = f'<button type="button" class="chip" data-filtro="*" aria-pressed="true">{u("todas")} <span class="mono">{len(CERTS)}</span></button>' + "".join(
        f'<button type="button" class="chip" data-filtro="{esc(k.lower())}" aria-pressed="false">{esc(k)} <span class="mono">{sum(1 for c in CERTS if c["inst"].startswith(k))}</span></button>'
        for k in insts)

    # linha do tempo: set/2024 a dez/2026
    def pos(ym):
        y, m = map(int, ym.split("-"))
        meses = (y - 2024) * 12 + (m - 9)
        return round(meses / 28 * 100, 2)
    grupos = {}
    for c in sorted(CERTS, key=lambda c: c["data"], reverse=True):
        if c["data"] >= "2024-09":
            grupos.setdefault(c["data"], []).append(c)
    marcos = ""
    for gi, (data, cs) in enumerate(grupos.items()):
        nomes = []
        for c in cs:
            k = c["inst"].split(" ")[0]
            if k not in nomes:
                nomes.append(k)
        rot = " + ".join(nomes) + (f" ×{len(cs)}" if len(cs) > 1 and len(nomes) == 1 else "")
        lado = "cima" if gi % 2 == 0 else "baixo"
        insts = " ".join(c["inst"].split(" ")[0].lower() for c in cs)
        marcos += (f'<a class="tl-ponto tl-{lado}" href="#c-{cs[0]["id"]}" style="--x:{pos(data)}%" data-inst="{esc(insts)}">'
                   f'<span class="tl-rot">{esc(rot)}<em class="mono">{esc(cs[0]["quando"][0])}</em></span></a>')
    anos = "".join(f'<span class="mono" style="--x:{pos(f"{a}-01")}%">{a}</span>' for a in (2025, 2026))
    ebac = f'<span class="tl-faixa" style="--a:0%;--b:{pos("2025-11")}%"><span class="mono">EBAC</span></span>'
    tl = f"""<div class="tl" data-rev style="--d:300ms"><p class="mono tl-k">{u("linha_tempo")}</p><div class="tl-eixo">{ebac}{marcos}{anos}</div></div>"""

    cards = "".join(
        cartao_cert(c, i).replace('<article class="cert"', f'<article id="c-{c["id"]}" class="cert"', 1)
        for i, c in enumerate(ordem))
    corpo = cab_pagina(u("badges_k"), "formacao_t", "formacao_sub", tl) + f"""
<section class="sec sec-pt0">
  <div class="filtros" role="group" aria-label="Filtrar por instituição" data-filtros="cert">{filtros}</div>
  <div class="certs-grade" data-grade>{cards}</div>
</section>
<dialog class="visor" data-visor><form method="dialog"><button class="visor-x" aria-label="Fechar">×</button></form><img alt=""></dialog>"""
    return pagina("formacao.html", "Formação · Paulo Machado",
                  "Certificações e badges de Paulo Machado: Databricks, USP ICMC, EBAC e FIAP.", corpo, "pg-formacao")


def p_projetos():
    def pasta(k, nome, itens, ativo=False):
        imgs = [p["img"] for p in itens if p.get("img")][:2]
        paps = "".join(f'<span class="pasta-pap{" p2" if j else ""}"><img src="{im}" alt="" loading="lazy"></span>' for j, im in enumerate(reversed(imgs)))
        if not imgs:
            paps = '<span class="pasta-pap"></span>'
        return (f'<button type="button" class="pasta" data-filtro="{k}" aria-pressed="{str(ativo).lower()}">'
                f'<span class="pasta-fig" aria-hidden="true"><span class="pasta-tras"></span>{paps}'
                f'<span class="pasta-frente"><span class="pasta-n">{len(itens):02d}</span><span class="mono pasta-ext">/{esc(k if k != "*" else "all")}</span></span></span>'
                f'<span class="pasta-nome">{nome}</span></button>')
    filtros = pasta("*", u("todos"), PROJETOS, True) + "".join(
        pasta(k, t(v), [p for p in PROJETOS if p["tipo"] == k]) for k, v in TIPOS.items())
    cards = "".join(cartao_proj(p, i) for i, p in enumerate(PROJETOS))
    corpo = cab_pagina(u("selecionados_k"), "projetos_t", "projetos_sub") + f"""
<section class="sec sec-pt0">
  <div class="pastas" role="group" aria-label="Pastas de projetos" data-filtros="proj">{filtros}</div>
  <p class="pasta-cab mono"><strong data-pasta-nome>{u("todos")}</strong><span><span data-pasta-n>{len(PROJETOS)}</span> repos · github.com/Wekoda</span></p>
  <div class="proj-grade" data-grade>{cards}</div>
  <p class="vazio mono" data-vazio hidden>{u("nenhum")}</p>
</section>"""
    return pagina("projetos.html", "Projetos · Paulo Machado",
                  "Todos os projetos públicos de Paulo Machado no GitHub, organizados em pastas: sites, app, machine learning, análise, Power BI, SQL e Python.", corpo, "pg-projetos")


def p_trajetoria():
    nomes = {f["id"]: f["nome"] for f in FRENTES}
    itens = []
    for i, e in enumerate(TRAJETORIA):
        marca = ""
        if e.get("atual"):
            marca = f'<span class="tag tag-acc"><i class="pulso"></i>{u("atual")}</span>'
        elif e.get("estudo"):
            marca = f'<span class="tag">{u("estudo")}</span>'
        itens.append(f"""<li class="etapa" data-rev style="--d:{i * 60}ms" data-frente="{e['frente']}">
  <span class="etapa-no" aria-hidden="true"></span>
  <p class="mono etapa-q">{esc(e['quando'])}</p>
  <div class="etapa-c">
    <div class="etapa-top"><h3>{t(e['cargo'])}</h3>{marca}</div>
    <p class="etapa-onde"><strong>{esc(e['onde'])}</strong><span class="mono">{esc(e['local'])}</span></p>
    <p class="etapa-l">{t(e['linha'])}</p>
    <ul class="stack"><li class="stack-f">{t(nomes[e['frente']])}</li>{''.join('<li>' + t(s) + '</li>' for s in e['stack'])}</ul>
  </div>
</li>""")
    idiomas = "".join(f"""<div class="idi" data-rev style="--d:{i * 80}ms">
  <div class="idi-top"><strong>{t(n)}</strong><span class="mono">{t(lv)}</span></div>
  <div class="idi-barra"><i style="--v:{v}%"></i></div>
</div>""" for i, (n, lv, v) in enumerate(IDIOMAS))
    corpo = cab_pagina(u("trajetoria_t"), "trajetoria_t", "trajetoria_sub") + f"""
<section class="sec sec-pt0">
  <ol class="linha-v" data-linha-v><span class="linha-v-prog" aria-hidden="true"></span>{''.join(itens)}</ol>
</section>
<section class="sec">
  <div class="sec-cab"><div><p class="mono kicker" data-rev>{u("idiomas_k")}</p><h2 class="sec-t" data-split>{u("idiomas_k")}</h2></div></div>
  <div class="idiomas-grade">{idiomas}</div>
</section>"""
    return pagina("trajetoria.html", "Trajetória · Paulo Machado",
                  "Experiência de Paulo Machado em dados, gestão e comunicação.", corpo, "pg-trajetoria")


def p_contato():
    wa = f"https://wa.me/{SITE['whatsapp']}"
    corpo = f"""
<section class="contato">
  <p class="mono kicker" data-rev>{u("nav_contato")}</p>
  <h1 class="contato-t" data-split>{u("contato_t")}</h1>
  <p class="pcab-sub" data-rev style="--d:200ms">{u("contato_sub")}</p>
  <button type="button" class="email-g" data-copiar="{SITE['email']}" data-rev style="--d:300ms">
    <span class="email-txt">{esc(SITE['email'])}</span>
    <span class="email-acao mono"><span data-copiar-rot>{u("copiar")}</span><span data-copiar-ok hidden>{u("copiado")}</span></span>
  </button>
  <div class="canais">
    <a class="canal" href="{wa}" target="_blank" rel="noopener" data-rev style="--d:350ms">{ICON["whatsapp"]}<span>WhatsApp</span><em class="mono">+55 12 99123-7529</em>{ICON["externo"]}</a>
    <a class="canal" href="{SITE['linkedin']}" target="_blank" rel="noopener" data-rev style="--d:420ms">{ICON["linkedin"]}<span>LinkedIn</span><em class="mono">/in/paulo-machado-data</em>{ICON["externo"]}</a>
    <a class="canal" href="{SITE['github']}" target="_blank" rel="noopener" data-rev style="--d:490ms">{ICON["github"]}<span>GitHub</span><em class="mono">@Wekoda</em>{ICON["externo"]}</a>
    <a class="canal" href="{esc(SITE['cv'])}" download data-rev style="--d:560ms">{ICON["doc"]}<span>{u("baixar_cv")}</span><em class="mono">.docx</em>{ICON["seta"]}</a>
  </div>
</section>"""
    return pagina("contato.html", "Contato · Paulo Machado", "Fale com Paulo Machado: e-mail, WhatsApp, LinkedIn e GitHub.", corpo, "pg-contato")


def p_404():
    corpo = f"""
<section class="nf">
  <canvas class="nf-canvas" data-outlier aria-hidden="true"></canvas>
  <p class="mono kicker">404</p>
  <h1 class="contato-t">{u("nf_t")}</h1>
  <p class="pcab-sub">{u("nf_sub")}</p>
  <a class="btn btn-acc" href="index.html">{u("nf_volta")} {ICON["seta"]}</a>
</section>"""
    out = pagina("404.html", "404 · Paulo Machado", "Página não encontrada.", corpo, "pg-404")
    # 404 é servida em qualquer caminho: usa endereços absolutos
    for a in ('href="assets/', 'src="assets/', 'href="index.html', 'href="formacao.html', 'href="projetos.html',
              'href="trajetoria.html', 'href="contato.html', "href=\"Curriculo"):
        out = out.replace(a, a[:a.index('"') + 1] + "/" + a[a.index('"') + 1:])
    return out


def main():
    paginas = {
        "index.html": p_inicio(),
        "formacao.html": p_formacao(),
        "projetos.html": p_projetos(),
        "trajetoria.html": p_trajetoria(),
        "contato.html": p_contato(),
        "404.html": p_404(),
    }
    for nome, conteudo in paginas.items():
        with open(os.path.join(ROOT, nome), "w", encoding="utf-8") as f:
            f.write(conteudo)
        print("gerado", nome, len(conteudo) // 1024, "KB")
    urls = "".join(f"<url><loc>{SITE['url']}{'' if p == 'index.html' else p}</loc></url>" for p, _ in PAGINAS)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE['url']}sitemap.xml\n")


if __name__ == "__main__":
    main()
