#!/usr/bin/env python3
"""Pega a foto (thumb da live atual) de cada canal da grade, pra card grande."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verificar_canais import lives_do_canal

html = open("site/index.html", encoding="utf-8").read()
padrao = re.compile(r'\{n:(\d+),\s*nome:"([^"]+)",\s*canal:"([^"]+)"[^}]*?channelId:"([^"]+)"(?:,\s*videoId:"([^"]+)")?', re.S)
resultado = {}
for n, nome, canal, cid, vid in padrao.findall(html):
    lives = lives_do_canal(cid, canal)
    if isinstance(lives, dict):
        print(n, nome, "ERRO", lives); continue
    # prefere a live que já está na grade; senão a com mais gente assistindo
    escolhida = next((l for l in lives if l["video_id"] == vid), None)
    if not escolhida and lives:
        escolhida = max(lives, key=lambda l: int(l.get("espectadores") or 0))
    resultado[n] = {"nome": nome, "lives": len(lives),
                    "video_id": escolhida["video_id"] if escolhida else None,
                    "titulo": escolhida["titulo"] if escolhida else None,
                    "embed": escolhida.get("embeddable") if escolhida else None}
    print(n, nome, "| lives:", len(lives), "| foto de:", resultado[n]["video_id"])
json.dump(resultado, open("ferramentas/dados/fotos-2026-12-27.json", "w"), ensure_ascii=False, indent=1)
