"""
APE 002 - Análisis de Estructuras Formales y Clausura de Kleene
Frontend: servidor Flask con interfaz web interactiva
"""

from flask import Flask, render_template_string, request, jsonify
from automatas_backend import (
    generar_cadenas, pertenece, union, concatenacion,
    kleene_star, kleene_plus, analizar_crecimiento
)

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>APE 002 · Clausura de Kleene</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;700;800&display=swap');

  :root {
    --bg: #0d0f14;
    --surface: #161a23;
    --border: #252b38;
    --accent: #00e5a0;
    --accent2: #7c6af7;
    --text: #e8eaf0;
    --muted: #6b7280;
    --mono: 'Space Mono', monospace;
    --sans: 'Syne', sans-serif;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    background: var(--bg);
    color: var(--text);
    font-family: var(--sans);
    min-height: 100vh;
  }

  header {
    border-bottom: 1px solid var(--border);
    padding: 1.5rem 2rem;
    display: flex;
    align-items: center;
    gap: 1rem;
  }
  header .badge {
    background: var(--accent);
    color: #000;
    font-family: var(--mono);
    font-size: 0.65rem;
    font-weight: 700;
    padding: 0.25rem 0.6rem;
    border-radius: 4px;
    letter-spacing: 0.08em;
  }
  header h1 {
    font-size: 1.1rem;
    font-weight: 800;
    color: var(--text);
  }
  header span { color: var(--muted); font-size: 0.85rem; margin-left: auto; }

  .layout {
    display: grid;
    grid-template-columns: 220px 1fr;
    min-height: calc(100vh - 65px);
  }

  nav {
    border-right: 1px solid var(--border);
    padding: 1.5rem 0;
  }
  nav .section-label {
    font-family: var(--mono);
    font-size: 0.6rem;
    color: var(--muted);
    letter-spacing: 0.12em;
    padding: 0 1.25rem 0.5rem;
    text-transform: uppercase;
  }
  nav button {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    width: 100%;
    background: none;
    border: none;
    color: var(--muted);
    font-family: var(--sans);
    font-size: 0.82rem;
    padding: 0.6rem 1.25rem;
    cursor: pointer;
    transition: color 0.15s, background 0.15s;
    text-align: left;
  }
  nav button:hover { color: var(--text); background: rgba(255,255,255,0.04); }
  nav button.active { color: var(--accent); background: rgba(0,229,160,0.06); }
  nav button .num {
    font-family: var(--mono);
    font-size: 0.65rem;
    color: inherit;
    opacity: 0.6;
    width: 16px;
  }

  main {
    padding: 2rem 2.5rem;
    max-width: 860px;
  }

  .panel { display: none; }
  .panel.active { display: block; }

  .panel-title {
    font-size: 1.5rem;
    font-weight: 800;
    margin-bottom: 0.4rem;
  }
  .panel-desc {
    color: var(--muted);
    font-size: 0.85rem;
    margin-bottom: 1.8rem;
    line-height: 1.6;
  }

  .form-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
    margin-bottom: 1.2rem;
  }
  .form-grid.single { grid-template-columns: 1fr; }
  .form-grid.triple { grid-template-columns: 1fr 1fr 1fr; }

  label {
    display: block;
    font-family: var(--mono);
    font-size: 0.68rem;
    color: var(--muted);
    letter-spacing: 0.08em;
    margin-bottom: 0.4rem;
    text-transform: uppercase;
  }
  input {
    width: 100%;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    color: var(--text);
    font-family: var(--mono);
    font-size: 0.85rem;
    padding: 0.6rem 0.8rem;
    transition: border-color 0.15s;
    outline: none;
  }
  input:focus { border-color: var(--accent); }

  .hint {
    font-family: var(--mono);
    font-size: 0.68rem;
    color: var(--muted);
    margin-top: 0.3rem;
  }

  .btn {
    background: var(--accent);
    color: #000;
    border: none;
    border-radius: 6px;
    font-family: var(--sans);
    font-weight: 700;
    font-size: 0.85rem;
    padding: 0.65rem 1.5rem;
    cursor: pointer;
    transition: opacity 0.15s;
    margin-top: 0.4rem;
  }
  .btn:hover { opacity: 0.85; }

  .result-box {
    margin-top: 1.5rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow: hidden;
  }
  .result-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.7rem 1rem;
    border-bottom: 1px solid var(--border);
  }
  .result-header span {
    font-family: var(--mono);
    font-size: 0.68rem;
    color: var(--muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }
  .result-header .count {
    background: rgba(0,229,160,0.15);
    color: var(--accent);
    font-family: var(--mono);
    font-size: 0.68rem;
    padding: 0.2rem 0.5rem;
    border-radius: 4px;
  }
  .result-content {
    padding: 1rem;
    max-height: 260px;
    overflow-y: auto;
  }

  .chips {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
  }
  .chip {
    background: rgba(124,106,247,0.15);
    color: var(--accent2);
    border: 1px solid rgba(124,106,247,0.25);
    font-family: var(--mono);
    font-size: 0.75rem;
    padding: 0.2rem 0.5rem;
    border-radius: 4px;
  }
  .chip.epsilon {
    background: rgba(0,229,160,0.12);
    color: var(--accent);
    border-color: rgba(0,229,160,0.25);
  }

  .bool-result {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    padding: 0.5rem 0;
  }
  .bool-true { color: var(--accent); font-weight: 700; font-size: 1.1rem; }
  .bool-false { color: #f87171; font-weight: 700; font-size: 1.1rem; }

  .growth-table {
    width: 100%;
    border-collapse: collapse;
  }
  .growth-table th, .growth-table td {
    font-family: var(--mono);
    font-size: 0.8rem;
    padding: 0.5rem 1rem;
    text-align: left;
    border-bottom: 1px solid var(--border);
  }
  .growth-table th { color: var(--muted); font-size: 0.68rem; text-transform: uppercase; }
  .growth-table td:last-child { color: var(--accent); }

  .bar-wrap { display: flex; align-items: center; gap: 0.6rem; }
  .bar {
    height: 8px;
    background: var(--accent2);
    border-radius: 4px;
    transition: width 0.4s ease;
    min-width: 4px;
  }

  .error { color: #f87171; font-family: var(--mono); font-size: 0.8rem; }

  ::-webkit-scrollbar { width: 4px; }
  ::-webkit-scrollbar-track { background: transparent; }
  ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }
</style>
</head>
<body>

<header>
  <div class="badge">APE 002</div>
  <h1>Estructuras Formales &amp; Clausura de Kleene</h1>
  <span>Teoría de Autómatas · UNL</span>
</header>

<div class="layout">
  <nav>
    <div class="section-label">Algoritmos</div>
    <button class="active" onclick="show('gen', this)"><span class="num">01</span> Generar Cadenas</button>
    <button onclick="show('per', this)"><span class="num">02</span> Pertenencia</button>
    <button onclick="show('uni', this)"><span class="num">03</span> Unión</button>
    <button onclick="show('con', this)"><span class="num">04</span> Concatenación</button>
    <button onclick="show('kstar', this)"><span class="num">05</span> Kleene Star (L*)</button>
    <button onclick="show('kplus', this)"><span class="num">06</span> Kleene Plus (L⁺)</button>
    <button onclick="show('crec', this)"><span class="num">07</span> Crecimiento</button>
  </nav>

  <main>

    <!-- 01 Generar Cadenas -->
    <div class="panel active" id="panel-gen">
      <div class="panel-title">Generar Cadenas</div>
      <div class="panel-desc">Genera todas las cadenas sobre un alfabeto Σ hasta una longitud máxima n.</div>
      <div class="form-grid">
        <div>
          <label>Alfabeto Σ</label>
          <input id="gen-alfa" value="a,b" placeholder="a,b,c">
          <div class="hint">Símbolos separados por coma</div>
        </div>
        <div>
          <label>Longitud máxima n</label>
          <input id="gen-n" type="number" value="3" min="1" max="6">
        </div>
      </div>
      <button class="btn" onclick="runGen()">Ejecutar</button>
      <div id="res-gen"></div>
    </div>

    <!-- 02 Pertenencia -->
    <div class="panel" id="panel-per">
      <div class="panel-title">Pertenencia</div>
      <div class="panel-desc">Verifica si una cadena w pertenece a un lenguaje L.</div>
      <div class="form-grid">
        <div>
          <label>Lenguaje L</label>
          <input id="per-lang" value="ab,ba,aa,bb" placeholder="ab,ba,ε">
          <div class="hint">Cadenas separadas por coma (usa ε para vacía)</div>
        </div>
        <div>
          <label>Cadena w</label>
          <input id="per-w" value="ab" placeholder="ab">
        </div>
      </div>
      <button class="btn" onclick="runPer()">Verificar</button>
      <div id="res-per"></div>
    </div>

    <!-- 03 Unión -->
    <div class="panel" id="panel-uni">
      <div class="panel-title">Unión de Lenguajes</div>
      <div class="panel-desc">Construye L1 ∪ L2 sin elementos repetidos.</div>
      <div class="form-grid">
        <div>
          <label>Lenguaje L1</label>
          <input id="uni-l1" value="a,ab,b" placeholder="a,b,ab">
        </div>
        <div>
          <label>Lenguaje L2</label>
          <input id="uni-l2" value="ab,ba,c" placeholder="ba,c">
        </div>
      </div>
      <button class="btn" onclick="runUni()">Unir</button>
      <div id="res-uni"></div>
    </div>

    <!-- 04 Concatenación -->
    <div class="panel" id="panel-con">
      <div class="panel-title">Concatenación</div>
      <div class="panel-desc">Construye todas las combinaciones L1 · L2 = {xy | x∈L1, y∈L2}.</div>
      <div class="form-grid">
        <div>
          <label>Lenguaje L1</label>
          <input id="con-l1" value="a,b" placeholder="a,b">
        </div>
        <div>
          <label>Lenguaje L2</label>
          <input id="con-l2" value="0,1" placeholder="0,1">
        </div>
      </div>
      <button class="btn" onclick="runCon()">Concatenar</button>
      <div id="res-con"></div>
    </div>

    <!-- 05 Kleene Star -->
    <div class="panel" id="panel-kstar">
      <div class="panel-title">Clausura de Kleene — L*</div>
      <div class="panel-desc">Genera L* = {ε} ∪ L ∪ L² ∪ … (cero o más repeticiones).</div>
      <div class="form-grid">
        <div>
          <label>Lenguaje L</label>
          <input id="kstar-l" value="a,b" placeholder="a,b">
        </div>
        <div>
          <label>Iteraciones máx.</label>
          <input id="kstar-iter" type="number" value="3" min="1" max="5">
        </div>
      </div>
      <button class="btn" onclick="runKstar()">Calcular L*</button>
      <div id="res-kstar"></div>
    </div>

    <!-- 06 Kleene Plus -->
    <div class="panel" id="panel-kplus">
      <div class="panel-title">Kleene Plus — L⁺</div>
      <div class="panel-desc">Genera L⁺ = L ∪ L² ∪ … (una o más repeticiones, sin ε).</div>
      <div class="form-grid">
        <div>
          <label>Lenguaje L</label>
          <input id="kplus-l" value="a,b" placeholder="a,b">
        </div>
        <div>
          <label>Iteraciones máx.</label>
          <input id="kplus-iter" type="number" value="3" min="1" max="5">
        </div>
      </div>
      <button class="btn" onclick="runKplus()">Calcular L⁺</button>
      <div id="res-kplus"></div>
    </div>

    <!-- 07 Crecimiento -->
    <div class="panel" id="panel-crec">
      <div class="panel-title">Crecimiento del Lenguaje</div>
      <div class="panel-desc">Muestra cuántas cadenas genera L* en cada iteración.</div>
      <div class="form-grid single">
        <div>
          <label>Lenguaje L</label>
          <input id="crec-l" value="a,b" placeholder="a,b">
        </div>
      </div>
      <button class="btn" onclick="runCrec()">Analizar</button>
      <div id="res-crec"></div>
    </div>

  </main>
</div>

<script>
function show(id, btn) {
  document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('nav button').forEach(b => b.classList.remove('active'));
  document.getElementById('panel-' + id).classList.add('active');
  btn.classList.add('active');
}

function parseLang(val) {
  return val.split(',').map(s => s.trim() === 'ε' ? '' : s.trim()).filter((v, i, a) => a.indexOf(v) === i);
}

function renderChips(arr, target) {
  const count = arr.length;
  const html = `<div class="result-box">
    <div class="result-header">
      <span>Resultado</span>
      <span class="count">${count} cadena${count !== 1 ? 's' : ''}</span>
    </div>
    <div class="result-content">
      <div class="chips">
        ${arr.map(c => `<span class="chip ${c === '' ? 'epsilon' : ''}">${c === '' ? 'ε' : c}</span>`).join('')}
      </div>
    </div>
  </div>`;
  document.getElementById(target).innerHTML = html;
}

async function post(endpoint, data) {
  const r = await fetch(endpoint, {
    method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(data)
  });
  return r.json();
}

async function runGen() {
  const alfa = parseLang(document.getElementById('gen-alfa').value);
  const n = parseInt(document.getElementById('gen-n').value);
  const res = await post('/api/generar', {alfabeto: alfa, max_len: n});
  renderChips(res.resultado, 'res-gen');
}

async function runPer() {
  const lang = parseLang(document.getElementById('per-lang').value);
  const w = document.getElementById('per-w').value.trim() === 'ε' ? '' : document.getElementById('per-w').value.trim();
  const res = await post('/api/pertenece', {cadena: w, lenguaje: lang});
  const icon = res.resultado ? '✓' : '✗';
  const cls = res.resultado ? 'bool-true' : 'bool-false';
  document.getElementById('res-per').innerHTML = `<div class="result-box">
    <div class="result-header"><span>Resultado</span></div>
    <div class="result-content">
      <div class="bool-result">
        <span class="${cls}">${icon}</span>
        <span>"${w || 'ε'}" <b>${res.resultado ? 'pertenece' : 'no pertenece'}</b> al lenguaje</span>
      </div>
    </div>
  </div>`;
}

async function runUni() {
  const l1 = parseLang(document.getElementById('uni-l1').value);
  const l2 = parseLang(document.getElementById('uni-l2').value);
  const res = await post('/api/union', {L1: l1, L2: l2});
  renderChips(res.resultado, 'res-uni');
}

async function runCon() {
  const l1 = parseLang(document.getElementById('con-l1').value);
  const l2 = parseLang(document.getElementById('con-l2').value);
  const res = await post('/api/concatenacion', {L1: l1, L2: l2});
  renderChips(res.resultado, 'res-con');
}

async function runKstar() {
  const l = parseLang(document.getElementById('kstar-l').value);
  const it = parseInt(document.getElementById('kstar-iter').value);
  const res = await post('/api/kleene_star', {L: l, max_iter: it});
  renderChips(res.resultado, 'res-kstar');
}

async function runKplus() {
  const l = parseLang(document.getElementById('kplus-l').value);
  const it = parseInt(document.getElementById('kplus-iter').value);
  const res = await post('/api/kleene_plus', {L: l, max_iter: it});
  renderChips(res.resultado, 'res-kplus');
}

async function runCrec() {
  const l = parseLang(document.getElementById('crec-l').value);
  const res = await post('/api/crecimiento', {L: l});
  const max = Math.max(...res.datos.map(d => d.cantidad));
  const rows = res.datos.map(d => {
    const w = Math.round((d.cantidad / max) * 160);
    return `<tr>
      <td>${d.iteracion}</td>
      <td>${d.cantidad}</td>
      <td><div class="bar-wrap"><div class="bar" style="width:${w}px"></div></div></td>
    </tr>`;
  }).join('');
  document.getElementById('res-crec').innerHTML = `<div class="result-box">
    <div class="result-header"><span>Crecimiento por iteración</span></div>
    <div class="result-content">
      <table class="growth-table">
        <thead><tr><th>Iteración</th><th>Cadenas en L*</th><th>Proporción</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  </div>`;
}
</script>
</body>
</html>
"""


# ── API endpoints ──────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template_string(HTML)


@app.route("/api/generar", methods=["POST"])
def api_generar():
    data = request.json
    resultado = generar_cadenas(data["alfabeto"], data["max_len"])
    return jsonify({"resultado": resultado})


@app.route("/api/pertenece", methods=["POST"])
def api_pertenece():
    data = request.json
    resultado = pertenece(data["cadena"], data["lenguaje"])
    return jsonify({"resultado": resultado})


@app.route("/api/union", methods=["POST"])
def api_union():
    data = request.json
    resultado = union(data["L1"], data["L2"])
    return jsonify({"resultado": resultado})


@app.route("/api/concatenacion", methods=["POST"])
def api_concatenacion():
    data = request.json
    resultado = concatenacion(data["L1"], data["L2"])
    return jsonify({"resultado": resultado})


@app.route("/api/kleene_star", methods=["POST"])
def api_kleene_star():
    data = request.json
    resultado = kleene_star(data["L"], data["max_iter"])
    return jsonify({"resultado": resultado})


@app.route("/api/kleene_plus", methods=["POST"])
def api_kleene_plus():
    data = request.json
    resultado = kleene_plus(data["L"], data["max_iter"])
    return jsonify({"resultado": resultado})


@app.route("/api/crecimiento", methods=["POST"])
def api_crecimiento():
    data = request.json
    datos = analizar_crecimiento(data["L"])
    return jsonify({"datos": datos})


if __name__ == "__main__":
    print("=" * 50)
    print("  APE 002 - Clausura de Kleene")
    print("  Abre http://localhost:5000 en tu navegador")
    print("=" * 50)
    app.run(debug=True, port=5000)