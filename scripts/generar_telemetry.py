import json
import os
import time
import urllib.request
from datetime import datetime, timezone

USUARIO = os.environ.get("GITHUB_REPOSITORY_OWNER", "HUGOOOGARC")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

APPS_PRODUCCION = [
    {
        "nombre": "VisionEdge Spatial AI (Visión Artificial)",
        "motor": "YOLOv8 + ByteTrack + Mapas de Calor",
        "url": "https://visionedge-spatial-ai.streamlit.app",
    },
    {
        "nombre": "NIDS IA · Centro de Operaciones (SOC)",
        "motor": "Random Forest + Isolation Forest (Zero-Day)",
        "url": "https://detector-intrusiones.streamlit.app",
    },
    {
        "nombre": "Predictor AIOps de Hardware y Discos",
        "motor": "Gradient Boosting + Telemetría S.M.A.R.T.",
        "url": "https://predictor-fallos-aiops.streamlit.app",
    },
    {
        "nombre": "Asistente Semántico Multi-PDF (384D)",
        "motor": "Transformer MiniLM + Similitud Coseno + MMR",
        "url": "https://asistente-estudio.streamlit.app",
    },
    {
        "nombre": "Escudo Anti-Phishing Híbrido (XAI)",
        "motor": "FeatureUnion TF-IDF + Auditoría URL Regex",
        "url": "https://detector-estafas.streamlit.app",
    },
]


def comprobar_app(url):
    inicio = time.perf_counter()
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (SOC-Telemetry-Monitor/5.0)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            latencia = int((time.perf_counter() - inicio) * 1000)
            if resp.status == 200:
                return "ONLINE", f"{latencia} ms", "#00F5D4"
            return f"HTTP {resp.status}", f"{latencia} ms", "#FFB703"
    except Exception:
        return "STANDBY", "Cloud Sleep", "#FFB703"


def obtener_datos_github():
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "HUGOOOGARC-Telemetry",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    try:
        req_user = urllib.request.Request(
            f"https://api.github.com/users/{USUARIO}", headers=headers
        )
        with urllib.request.urlopen(req_user, timeout=10) as r:
            user_data = json.loads(r.read().decode("utf-8"))

        req_repos = urllib.request.Request(
            f"https://api.github.com/users/{USUARIO}/repos?per_page=100",
            headers=headers,
        )
        with urllib.request.urlopen(req_repos, timeout=10) as r:
            repos_data = json.loads(r.read().decode("utf-8"))

        repos_publicos = user_data.get("public_repos", len(repos_data))
        estrellas = sum(repo.get("stargazers_count", 0) for repo in repos_data)
        return repos_publicos, estrellas
    except Exception:
        return 6, 0


def construir_header_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 240" width="100%" height="240">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060913" />
      <stop offset="50%" stop-color="#0D1528" />
      <stop offset="100%" stop-color="#071B24" />
    </linearGradient>
    <linearGradient id="cyanGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00F5D4" />
      <stop offset="50%" stop-color="#00BBF9" />
      <stop offset="100%" stop-color="#9B5DE5" />
    </linearGradient>
    <linearGradient id="scanBeam" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00F5D4" stop-opacity="0" />
      <stop offset="50%" stop-color="#00F5D4" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#00F5D4" stop-opacity="0" />
    </linearGradient>
    <pattern id="cyberGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1E293B" stroke-width="0.7" opacity="0.55" />
    </pattern>
    <filter id="neonGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <style>
      .title { font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-weight: 800; font-size: 48px; letter-spacing: 5px; fill: #FFFFFF; }
      .sub { font-family: 'Consolas', 'Courier New', monospace; font-size: 14px; fill: #00F5D4; letter-spacing: 1.5px; }
      .tag { font-family: 'Consolas', 'Courier New', monospace; font-size: 12px; fill: #94A3B8; }
      @keyframes scanMove {
        0% { transform: translateY(-40px); }
        100% { transform: translateY(240px); }
      }
      @keyframes pulseRing {
        0%, 100% { opacity: 0.35; r: 4; }
        50% { opacity: 1; r: 6.5; }
      }
      .scanner { animation: scanMove 4.5s linear infinite; }
      .node { animation: pulseRing 2.6s ease-in-out infinite; }
    </style>
  </defs>

  <rect width="1000" height="240" rx="14" fill="url(#bgGrad)" />
  <rect width="1000" height="240" rx="14" fill="url(#cyberGrid)" />
  <rect x="2" y="2" width="996" height="236" rx="13" fill="none" stroke="url(#cyanGrad)" stroke-width="1.5" opacity="0.7" />

  <rect class="scanner" x="0" y="0" width="1000" height="36" fill="url(#scanBeam)" />

  <path d="M 22 45 L 22 22 L 55 22" fill="none" stroke="#00F5D4" stroke-width="2.5" />
  <path d="M 978 45 L 978 22 L 945 22" fill="none" stroke="#00F5D4" stroke-width="2.5" />
  <path d="M 22 195 L 22 218 L 55 218" fill="none" stroke="#9B5DE5" stroke-width="2.5" />
  <path d="M 978 195 L 978 218 L 945 218" fill="none" stroke="#9B5DE5" stroke-width="2.5" />

  <circle class="node" cx="75" cy="120" r="5" fill="#00F5D4" filter="url(#neonGlow)" />
  <line x1="82" y1="120" x2="155" y2="120" stroke="#00F5D4" stroke-width="1" stroke-dasharray="4 4" opacity="0.6" />
  <circle class="node" cx="925" cy="120" r="5" fill="#9B5DE5" filter="url(#neonGlow)" />
  <line x1="845" y1="120" x2="918" y2="120" stroke="#9B5DE5" stroke-width="1" stroke-dasharray="4 4" opacity="0.6" />

  <text x="500" y="54" text-anchor="middle" class="tag">[ SYSTEM :: COMPUTER_VISION_&amp;_AI_SECURITY_CENTER // SMR ]</text>
  <text x="500" y="122" text-anchor="middle" class="title" filter="url(#neonGlow)">HUGOOOGARC</text>
  <line x1="220" y1="142" x2="780" y2="142" stroke="url(#cyanGrad)" stroke-width="2" />
  <text x="500" y="174" text-anchor="middle" class="sub">COMPUTER VISION • CYBERSECURITY • APPLIED MACHINE LEARNING</text>
  <text x="500" y="204" text-anchor="middle" class="tag">YOLOv8 Spatial AI  |  NIDS Forensics  |  AIOps S.M.A.R.T.  |  Transformers 384D</text>
</svg>"""


def construir_telemetry_svg(resultados_apps, repos_publicos, estrellas, fecha_utc):
    filas_svg = ""
    y_pos = 78

    for idx, app in enumerate(resultados_apps):
        delay = idx * 0.4
        filas_svg += f"""
        <g transform="translate(30, {y_pos})">
          <rect x="0" y="0" width="600" height="42" rx="7" fill="#0F172A" stroke="#1E293B" stroke-width="1.2" />
          <circle cx="20" cy="21" r="4.5" fill="{app['color']}">
            <animate attributeName="opacity" values="1;0.25;1" dur="2s" begin="{delay}s" repeatCount="indefinite" />
          </circle>
          <text x="36" y="18" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="700" fill="#F8FAFC">{app['nombre']}</text>
          <text x="36" y="33" font-family="Consolas, monospace" font-size="10.5" fill="#94A3B8">{app['motor']}</text>
          <rect x="445" y="8" width="140" height="26" rx="5" fill="#060913" stroke="{app['color']}" stroke-width="1" />
          <text x="515" y="25" text-anchor="middle" font-family="Consolas, monospace" font-size="11" font-weight="700" fill="{app['color']}">{app['estado']} · {app['latencia']}</text>
        </g>
        """
        y_pos += 48

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 335" width="100%" height="335">
  <rect width="1000" height="335" rx="14" fill="#070B14" stroke="#1E293B" stroke-width="1.5" />

  <path d="M 14 0 L 986 0 Q 1000 0 1000 14 L 1000 42 L 0 42 L 0 14 Q 0 0 14 0 Z" fill="#0F172A" />
  <circle cx="24" cy="21" r="5" fill="#FF5F56" />
  <circle cx="44" cy="21" r="5" fill="#FFBD2E" />
  <circle cx="64" cy="21" r="5" fill="#27C93F" />
  <text x="90" y="26" font-family="Consolas, monospace" font-size="12.5" font-weight="700" fill="#00F5D4">SOC-TELEMETRY // LIVE PRODUCTION MONITOR (5 NODES)</text>
  <text x="970" y="26" text-anchor="end" font-family="Consolas, monospace" font-size="11" fill="#64748B">LAST SCAN: {fecha_utc}</text>

  <text x="32" y="66" font-family="Consolas, monospace" font-size="12" font-weight="700" fill="#E2E8F0">📡 SERVICIOS DE IA EN PRODUCCIÓN (STREAMLIT CLOUD)</text>
  {filas_svg}

  <text x="660" y="66" font-family="Consolas, monospace" font-size="12" font-weight="700" fill="#E2E8F0">🧠 MÉTRICAS DE INGENIERÍA</text>

  <rect x="660" y="86" width="150" height="106" rx="8" fill="#0F172A" stroke="#00F5D4" stroke-width="1" />
  <text x="735" y="132" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="800" fill="#00F5D4">YOLOv8</text>
  <text x="735" y="156" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="700" fill="#00F5D4">+ ByteTrack</text>
  <text x="735" y="176" text-anchor="middle" font-family="Consolas, monospace" font-size="10.5" fill="#94A3B8">VISIÓN ARTIFICIAL</text>

  <rect x="822" y="86" width="148" height="106" rx="8" fill="#0F172A" stroke="#9B5DE5" stroke-width="1" />
  <text x="896" y="130" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="800" fill="#9B5DE5">494K</text>
  <text x="896" y="156" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#9B5DE5">Flujos TCP/IP</text>
  <text x="896" y="176" text-anchor="middle" font-family="Consolas, monospace" font-size="10.5" fill="#94A3B8">NIDS SOC FORENSE</text>

  <rect x="660" y="202" width="150" height="106" rx="8" fill="#0F172A" stroke="#00BBF9" stroke-width="1" />
  <text x="735" y="246" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="800" fill="#00BBF9">384D</text>
  <text x="735" y="272" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#00BBF9">Transformers</text>
  <text x="735" y="292" text-anchor="middle" font-family="Consolas, monospace" font-size="10.5" fill="#94A3B8">BÚSQUEDA SEMÁNTICA</text>

  <rect x="822" y="202" width="148" height="106" rx="8" fill="#0F172A" stroke="#1E293B" stroke-width="1.2" />
  <text x="896" y="246" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="800" fill="#F8FAFC">5 / 5</text>
  <text x="896" y="272" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC">Sistemas</text>
  <text x="896" y="292" text-anchor="middle" font-family="Consolas, monospace" font-size="10.5" fill="#94A3B8">EN PRODUCCIÓN</text>
</svg>"""


def main():
    os.makedirs("assets", exist_ok=True)
    resultados = []
    for app in APPS_PRODUCCION:
        estado, latencia, color = comprobar_app(app["url"])
        resultados.append(
            {
                "nombre": app["nombre"],
                "motor": app["motor"],
                "estado": estado,
                "latencia": latencia,
                "color": color,
            }
        )

    repos_pub, estrellas = obtener_datos_github()
    ahora_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    with open("assets/header_cyber.svg", "w", encoding="utf-8") as f:
        f.write(construir_header_svg())

    with open("assets/soc_telemetry.svg", "w", encoding="utf-8") as f:
        f.write(construir_telemetry_svg(resultados, repos_pub, estrellas, ahora_utc))

    print("SVGs de telemetría (5 nodos) generados correctamente.")


if __name__ == "__main__":
    main()
