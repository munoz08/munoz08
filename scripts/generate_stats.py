#!/usr/bin/env python3
import json
import os
import urllib.request
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.environ.get("GITHUB_USERNAME", "munoz08")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path("assets/stats")
OUT.mkdir(parents=True, exist_ok=True)

def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-stats-generator"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def fetch_repositories():
    repos, page = [], 1
    while True:
        batch = api(f"/users/{USERNAME}/repos?per_page=100&page={page}&type=owner")
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos

def overview_svg(rows):
    lines = []
    y = 105
    for label, value in rows:
        lines.append(f'<text x="48" y="{y}" class="label">{escape(str(label))}</text>')
        lines.append(f'<text x="850" y="{y}" text-anchor="end" class="value">{escape(str(value))}</text>')
        y += 38
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="270" viewBox="0 0 900 270">
<defs><linearGradient id="bg"><stop stop-color="#7F1D1D"/><stop offset="1" stop-color="#111827"/></linearGradient></defs>
<style>.title{{font:700 25px Arial;fill:#fff}}.label{{font:16px Arial;fill:#cbd5e1}}.value{{font:bold 17px Arial;fill:#f87171}}.note{{font:12px Arial;fill:#94a3b8}}</style>
<rect width="100%" height="100%" rx="18" fill="url(#bg)" stroke="#334155"/>
<text x="48" y="55" class="title">Resumen de GitHub</text>
{''.join(lines)}
<text x="48" y="250" class="note">Datos consultados desde la API de GitHub · @{escape(USERNAME)}</text>
</svg>'''

def languages_svg(languages):
    total = sum(languages.values())
    palette = ["#991B1B", "#22c55e", "#f59e0b", "#a78bfa", "#f472b6", "#14b8a6", "#fb7185", "#94a3b8"]
    parts = []
    top = languages.most_common(8)
    if total:
        x = 45
        for i, (name, amount) in enumerate(top):
            width = 810 * amount / total
            parts.append(f'<rect x="{x:.2f}" y="88" width="{max(width-2, 1):.2f}" height="18" rx="5" fill="{palette[i]}"/>')
            x += width
        for i, (name, amount) in enumerate(top):
            col, row = i % 2, i // 2
            lx, ly = 45 + col * 420, 150 + row * 30
            parts.append(f'<circle cx="{lx+6}" cy="{ly-5}" r="6" fill="{palette[i]}"/>')
            parts.append(f'<text x="{lx+22}" y="{ly}" class="label">{escape(name)}</text>')
            parts.append(f'<text x="{lx+390}" y="{ly}" text-anchor="end" class="value">{amount/total*100:.1f}%</text>')
    else:
        parts.append('<text x="45" y="110" class="label">Todavía no hay datos de lenguajes para mostrar.</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="290" viewBox="0 0 900 290">
<defs><linearGradient id="bg"><stop stop-color="#7F1D1D"/><stop offset="1" stop-color="#111827"/></linearGradient></defs>
<style>.title{{font:700 25px Arial;fill:#fff}}.label{{font:16px Arial;fill:#cbd5e1}}.value{{font:bold 16px Arial;fill:#f87171}}.note{{font:12px Arial;fill:#94a3b8}}</style>
<rect width="100%" height="100%" rx="18" fill="url(#bg)" stroke="#334155"/>
<text x="45" y="52" class="title">Lenguajes por tamaño de código</text>
{''.join(parts)}
<text x="45" y="270" class="note">Distribución de lenguajes en repositorios públicos propios de @{escape(USERNAME)}</text>
</svg>'''

def main():
    repos = fetch_repositories()
    own = [repo for repo in repos if not repo.get("fork", False)]
    languages = Counter()
    for repo in repos:
        try:
            endpoint = repo["languages_url"].replace("https://api.github.com", "")
            languages.update(api(endpoint))
        except Exception as error:
            print(f"No se pudieron consultar los lenguajes de {repo.get('name')}: {error}")
    rows = [
        ("Repositorios propios (sin forks)", len(own)),
        ("Repositorios públicos totales", len(repos)),
        ("Estrellas recibidas", sum(r.get("stargazers_count", 0) for r in repos)),
        ("Forks recibidos", sum(r.get("forks_count", 0) for r in repos)),
        ("Lenguajes detectados", len(languages)),
    ]
    (OUT / "overview.svg").write_text(overview_svg(rows), encoding="utf-8")
    (OUT / "languages.svg").write_text(languages_svg(languages), encoding="utf-8")
    print(f"Tarjetas generadas para @{USERNAME}.")

if __name__ == "__main__":
    main()
