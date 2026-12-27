#!/usr/bin/env python3
"""Auditoria: quais lives da grade são 24h de verdade e quais são temporárias.

Para cada canal da grade, lista as lives atuais com a data em que cada uma
começou (actualStartTime). Live rodando há semanas/meses = canal 24h.
Live temática (Natal, Halloween, temporada, férias) ou que começou há
poucos dias = temporária, vai acabar e o canal da grade morre junto.
"""
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verificar_canais import get  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
html = (RAIZ / "site" / "index.html").read_text(encoding="utf-8")

# canais da grade: número, nome, channelId, videoId opcional
padrao = re.compile(
    r'\{n:(\d+),\s*nome:"([^"]+)",.*?channelId:"([^"]+)"'
    r'(?:,\s*videoId:"([^"]+)")?', re.S)
grade = [(int(n), nome, cid, vid or None)
         for n, nome, cid, vid in padrao.findall(html)]

canais_unicos = {}
for n, nome, cid, vid in grade:
    canais_unicos.setdefault(cid, []).append((n, nome, vid))

agora = datetime.now(timezone.utc)
for cid, entradas in canais_unicos.items():
    rotulo = ", ".join(f"{n} {nome}" for n, nome, _ in entradas)
    status, data = get("search", {
        "part": "snippet", "channelId": cid, "eventType": "live",
        "type": "video", "maxResults": 25})
    lives = [it["id"]["videoId"] for it in data.get("items", [])]
    print(f"\n== {rotulo}  ({len(lives)} live(s) agora)")
    if not lives:
        print("   sem live")
        continue
    status, det = get("videos", {
        "part": "snippet,liveStreamingDetails", "id": ",".join(lives)})
    for v in det.get("items", []):
        inicio = v.get("liveStreamingDetails", {}).get("actualStartTime")
        idade = "?"
        if inicio:
            dt = datetime.fromisoformat(inicio.replace("Z", "+00:00"))
            dias = (agora - dt).total_seconds() / 86400
            idade = f"{dias:.1f} dias no ar (desde {dt.date()})"
        na_grade = "NA GRADE" if any(v["id"] == vid for _, _, vid in entradas) \
            else "fora da grade"
        print(f"   [{na_grade}] {v['id']} · {idade}")
        print(f"      {v['snippet'].get('title')}")
