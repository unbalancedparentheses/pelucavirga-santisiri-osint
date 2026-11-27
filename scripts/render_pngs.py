#!/usr/bin/env python3
"""
Render publication-grade PNG images for X / social sharing from verified repo data
using headless Chromium.
"""

from pathlib import Path
import subprocess

ROOT = Path("/home/unbalancedparen/projects/pelucavirga-santisiri-osint")
CHARTS = ROOT / "charts"
TMP = ROOT / "charts" / "_tmp_html"
TMP.mkdir(parents=True, exist_ok=True)

CARD1_HTML = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"/>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1200px; height: 675px;
    background: #0b1120;
    color: #f8fafc;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    padding: 36px 42px;
    display: flex; flex-direction: column; justify-content: space-between;
  }
  .header { display: flex; justify-content: space-between; align-items: flex-start; border-bottom: 1px solid #1e293b; padding-bottom: 16px; }
  .tag { display: inline-block; background: #1e293b; color: #38bdf8; font-size: 12px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; padding: 4px 10px; border-radius: 6px; margin-bottom: 8px; }
  h1 { font-size: 28px; font-weight: 800; color: #ffffff; letter-spacing: -0.02em; }
  .sub { font-size: 14px; color: #94a3b8; margin-top: 5px; }
  .meta-box { background: #111827; border: 1px solid #334155; border-radius: 10px; padding: 10px 16px; text-align: right; }
  .meta-box .big { font-size: 20px; font-weight: 800; color: #f97316; }
  .meta-box .small { font-size: 12px; color: #94a3b8; margin-top: 2px; }

  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 18px; flex: 1; }
  .card { background: #111827; border: 1px solid #1e293b; border-radius: 12px; padding: 18px 20px; display: flex; flex-direction: column; justify-content: space-between; }
  .card.c1 { border-left: 4px solid #f97316; }
  .card.c2 { border-left: 4px solid #38bdf8; }
  .card.c3 { border-left: 4px solid #a855f7; }
  .card.c4 { border-left: 4px solid #22c55e; }
  .circle-label { font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.07em; margin-bottom: 10px; }
  .c1 .circle-label { color: #fb923c; }
  .c2 .circle-label { color: #38bdf8; }
  .c3 .circle-label { color: #c084fc; }
  .c4 .circle-label { color: #4ade80; }
  .item { margin-bottom: 10px; }
  .item:last-child { margin-bottom: 0; }
  .handle { font-size: 17px; font-weight: 700; color: #ffffff; }
  .badge { font-size: 11px; font-weight: 600; background: #1e293b; color: #cbd5e1; padding: 2px 7px; border-radius: 99px; margin-left: 6px; vertical-align: middle; }
  .rank { font-size: 11px; font-weight: 700; background: #312e81; color: #c7d2fe; padding: 2px 7px; border-radius: 99px; margin-left: 4px; vertical-align: middle; }
  .desc { font-size: 13px; color: #cbd5e1; margin-top: 3px; line-height: 1.38; }

  .footer { display: flex; justify-content: space-between; align-items: center; gap: 24px; border-top: 1px solid #1e293b; padding-top: 12px; margin-top: 14px; font-size: 12px; color: #94a3b8; }
  .footer strong { color: #e2e8f0; }
  .footer .repo { white-space: nowrap; color: #38bdf8; font-weight: 600; }
  .handle-row { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
</style>
</head>
<body>
  <div class="header">
    <div>
      <div class="tag">OSINT · Grafo de Seguidores · X API v2</div>
      <h1>4 círculos distintos de @santisiri siguen a @PelucaVirga</h1>
      <div class="sub">Cuenta creada el 25 may 2024 · 0 tuits ni respuestas hasta el 20 sep 2026 · 31 seguidores totales (12 con vínculo directo)</div>
    </div>
    <div class="meta-box">
      <div class="big">31 seguidores</div>
      <div class="small">21 tuits · 3 seguidos<br/>0 tuits por 2+ años</div>
    </div>
  </div>

  <div class="grid">
    <div class="card c1">
      <div>
        <div class="circle-label">1. Familia directa</div>
        <div class="item">
          <span class="handle">@porliniers</span><span class="badge">641.113 seg.</span><span class="rank">#19</span>
          <div class="desc"><strong>Ricardo Siri (Liniers), hermano de Santiago Siri.</strong> Sigue a una cuenta anónima de 31 seguidores llamada "Mierdahumana" (@PelucaVirga).</div>
        </div>
      </div>
      <div class="desc" style="color:#94a3b8; font-size:12px;">+ 21 intercambios públicos registrados con @santisiri.</div>
    </div>

    <div class="card c2">
      <div>
        <div class="circle-label">2. Animación infantil · Plim Plim / Pocoyó</div>
        <div class="item">
          <span class="handle">@vlopezcom</span><span class="badge">862 seg.</span><span class="rank">#26 más antiguo</span>
          <div class="desc"><strong>Víctor M. López</strong>, MD de Zinkia / Pocoyó (España). Colaborador de animación infantil entrevistado en @UrbanaPlayFM junto al creador de Plim Plim (RT de @santisiri).</div>
        </div>
      </div>
      <div class="desc" style="color:#94a3b8; font-size:12px;">Siri figura en el directorio de Plim Plim desde mar 2024 (2 meses antes de crearse @PelucaVirga).</div>
    </div>

    <div class="card c3">
      <div>
        <div class="circle-label">3. Crypto · Beta tester de $UBI (2021)</div>
        <div class="item">
          <span class="handle">@jorgeclaypole</span><span class="badge">51 seg.</span><span class="rank">#27 más antiguo</span>
          <div class="desc">Cuenta diminuta de 51 seguidores que fue <strong>beta tester temprano de $UBI / Proof of Humanity</strong> con Siri en 2021 (<em>"$ubi being drip to @jorgeclaypole's wallet"</em>).</div>
        </div>
      </div>
      <div class="desc" style="color:#94a3b8; font-size:12px;">También en el grafo: @emivelazquez6, @ignaluna98 y @ferfperalta (17+ replies de Siri).</div>
    </div>

    <div class="card c4">
      <div>
        <div class="circle-label">4. Amigos personales y círculo literario</div>
        <div class="item">
          <span class="handle">@elenriquecampos</span><span class="badge">924 seg.</span><span class="rank">#28</span>
          <div class="desc"><em>"my friend @elenriquecampos"</em> — saludó por cumpleaños a Siri, Pia Mancini y Roma Siri.</div>
        </div>
        <div class="item">
          <div class="handle-row">
            <span><span class="handle">@liendovictoria</span><span class="badge">21k</span><span class="rank">#29</span></span>
            <span><span class="handle">@poliamida</span><span class="badge">38.8k</span><span class="rank">#31</span></span>
            <span><span class="handle">@GonzaloGarces5</span><span class="badge">13.7k</span><span class="rank">#30</span></span>
          </div>
          <div class="desc">Los seguidores más antiguos (#28–#31) de una cuenta sin tuits durante 2 años.</div>
        </div>
      </div>
    </div>
  </div>

  <div class="footer">
    <span><strong>Patrón típico de sincronización de contactos en X</strong> ("Tu contacto se unió a X") al crear una cuenta con un número o mail guardado en agendas.</span>
    <span class="repo">github.com/unbalancedparentheses/pelucavirga-santisiri-osint</span>
  </div>
</body>
</html>
"""

CARD2_HTML = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"/>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1200px; height: 675px;
    background: #0b1120;
    color: #f8fafc;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    padding: 26px 40px 24px 40px;
    display: flex; flex-direction: column; justify-content: space-between;
  }
  .header { border-bottom: 1px solid #1e293b; padding-bottom: 11px; }
  .tag { display: inline-block; background: #1e293b; color: #fb923c; font-size: 12px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; padding: 4px 10px; border-radius: 6px; margin-bottom: 6px; }
  h1 { font-size: 27px; font-weight: 800; color: #ffffff; letter-spacing: -0.02em; }
  .sub { font-size: 13.5px; color: #94a3b8; margin-top: 3px; }

  .panel { background: #111827; border: 1px solid #1e293b; border-radius: 14px; padding: 16px 20px; margin-top: 12px; }
  .panel-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 11px; }
  .panel-title { font-size: 16.5px; font-weight: 800; color: #ffffff; }
  .delta { font-size: 13.5px; font-weight: 800; padding: 4px 12px; border-radius: 99px; white-space: nowrap; }
  .delta-red { background: #450a0a; color: #fca5a5; border: 1px solid #dc2626; }
  .delta-amber { background: #431407; color: #fdba74; border: 1px solid #ea580c; }

  .timeline { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
  .timeline-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
  .step { background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 12px 14px; }
  .step.ss { border-top: 3px solid #3b82f6; }
  .step.pv { border-top: 3px solid #f97316; }
  .step.del { border-top: 3px solid #ef4444; background: #1c1014; border-color: #7f1d1d; }
  .time { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12.5px; font-weight: 700; color: #94a3b8; margin-bottom: 4px; }
  .who { font-size: 14.5px; font-weight: 800; margin-bottom: 5px; }
  .ss .who { color: #60a5fa; }
  .pv .who { color: #fb923c; }
  .del .who { color: #f87171; }
  .quote { font-size: 13px; color: #e2e8f0; line-height: 1.4; }
  .note { font-size: 11.5px; color: #94a3b8; margin-top: 6px; }

  .footer { display: flex; justify-content: space-between; align-items: center; gap: 20px; border-top: 1px solid #1e293b; padding-top: 10px; margin-top: 10px; font-size: 12px; color: #94a3b8; }
  .footer strong { color: #e2e8f0; }
  .footer .repo { white-space: nowrap; color: #38bdf8; font-weight: 600; }
  .handle-row { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
</style>
</head>
<body>
  <div class="header">
    <div class="tag">OSINT · Sincronización Temporal &amp; Temática · Hora ART (UTC-3)</div>
    <h1>Dos coincidencias verificables al segundo y al minuto</h1>
    <div class="sub">Timestamps extraídos de la API v2 de X y decodificación exacta de Snowflake ID · 0 colisiones simultáneas (&lt;30s)</div>
  </div>

  <div class="panel">
    <div class="panel-head">
      <div class="panel-title">Caso A · 28 de octubre de 2026 — Tuit borrado en el propio hilo de @santisiri</div>
      <div class="delta delta-red">Δ = +47,9 segundos</div>
    </div>
    <div class="timeline">
      <div class="step ss">
        <div class="time">15:51:53 ART</div>
        <div class="who">@santisiri · Retuit</div>
        <div class="quote">Retuitea foto de @DiPace4: <em>"#Conferencia Del otro lado del charco con @santisiri Bo!! 🇺🇾"</em></div>
        <div class="note">ID: 2115516921471021230</div>
      </div>
      <div class="step ss">
        <div class="time">15:52:04 ART (+11s)</div>
        <div class="who">@santisiri · Respuesta</div>
        <div class="quote"><em>"@DiPace4 un lujo la charla toda esta mañana!"</em></div>
        <div class="note">ID: 2115516967214084526 · No volvió a tuitear por 3 horas.</div>
      </div>
      <div class="step del">
        <div class="time">15:52:51.9 ART (+47,9s)</div>
        <div class="who">@PelucaVirga · Respuesta BORRADA</div>
        <div class="quote">Responde en ese mismo hilo <strong>sin seguir ni a @DiPace4 ni a @santisiri</strong> y luego borra el tuit.</div>
        <div class="note">Snowflake ID: 2115517168108634439 · Evidencia: reply de @notengo19866.</div>
      </div>
    </div>
  </div>

  <div class="panel">
    <div class="panel-head">
      <div class="panel-title">Caso B · 17 de octubre de 2026 — Defensa sincronizada de Hernán Casciari</div>
      <div class="delta delta-amber">Δ = +3 min 49 seg</div>
    </div>
    <div class="timeline-2">
      <div class="step pv">
        <div class="time">10:31:20 ART</div>
        <div class="who">@PelucaVirga · Cita a @Miss_Peruu</div>
        <div class="quote"><em>"Sobre el tema Casciari... <strong>Casciari entregó TODAS las películas.</strong> Quizás no fue lo más inteligente decir en la radio que todos iban a ganar algo, pero sí dio la cara."</em></div>
        <div class="note">ID: 2111449987133649365</div>
      </div>
      <div class="step ss">
        <div class="time">10:35:09 ART (+3m 49s)</div>
        <div class="who">@santisiri · Cita a @elprimerfeca</div>
        <div class="quote"><em>"<strong>si existen las películas</strong> hablar de estafa me parece muy tirado de los pelos y un tanto mala leche. un negocio puede salir bien o salir mal..."</em></div>
        <div class="note">ID: 2111450945838264811</div>
      </div>
    </div>
  </div>

  <div class="footer">
    <span><strong>También el 22 oct:</strong> ambos defendieron a @mgonto / @mbeaudroit (Belo) contra @maxifirtman con 21 min de diferencia.</span>
    <span class="repo">github.com/unbalancedparentheses/pelucavirga-santisiri-osint</span>
  </div>
</body>
</html>
"""

def wrap_svg(svg_path: Path, w: int, h: int) -> str:
    svg = svg_path.read_text(encoding="utf-8")
    return f"""<!doctype html><html><head><meta charset="utf-8"/><style>
    *{{margin:0;padding:0;}} body{{width:{w}px;height:{h}px;background:#ffffff;overflow:hidden;}}
    svg{{display:block;width:{w}px;height:{h}px;}}
    </style></head><body>{svg}</body></html>"""

jobs = [
    ("card_1_social_graph", CARD1_HTML, 1200, 675),
    ("card_2_timelines", CARD2_HTML, 1200, 675),
    ("card_3_posting_hours", wrap_svg(CHARTS / "posting_hours.svg", 900, 400), 900, 400),
    ("card_4_monte_carlo", wrap_svg(CHARTS / "monte_carlo_gaps.svg", 900, 400), 900, 400),
]

for name, html, w, h in jobs:
    hpath = TMP / f"{name}.html"
    ppath = CHARTS / f"{name}.png"
    hpath.write_text(html, encoding="utf-8")
    cmd = [
        "chromium",
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        f"--window-size={w},{h}",
        "--force-device-scale-factor=2",
        f"--screenshot={ppath}",
        f"file://{hpath}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"RENDERED: {ppath} ({ppath.stat().st_size // 1024} KB)")
