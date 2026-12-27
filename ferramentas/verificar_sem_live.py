#!/usr/bin/env python3
"""Segunda passada: canais sem live no search — upcoming e lives recentes."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verificar_canais import get  # noqa: E402

CANAIS = {
    "Ursos sem Curso": "UCY0GuWLnEfjbdtYx5gZ8i0A",
    "Cartoon Network Brasil": "UC1toK6UDXwreacdepXYcyqA",
    "Miraculous Ladybug": "UCBDEu1tO_K4CpfHJqo6jxmQ",
    "Discovery Kids Brasil": "UCb7mSDa6UVj6ZEbvpd8_iyg",
    "Pica-Pau": "UCiFg-2CjsG_xcSsHNjDeLpw",
}

for nome, cid in CANAIS.items():
    print(f"\n== {nome} ({cid})")
    for evento in ("live", "upcoming", "completed"):
        status, data = get("search", {
            "part": "snippet", "channelId": cid, "eventType": evento,
            "type": "video", "maxResults": 5, "order": "date"})
        itens = data.get("items", [])
        print(f" {evento}: HTTP {status}, {len(itens)}")
        for it in itens:
            print(f"   {it['id'].get('videoId')} :: {it['snippet'].get('title')}")
    # vídeos recentes do canal (pra ver se live é recorrente)
    status, data = get("search", {
        "part": "snippet", "channelId": cid, "type": "video",
        "maxResults": 5, "order": "date"})
    print(f" recentes: HTTP {status}")
    for it in data.get("items", []):
        sn = it["snippet"]
        print(f"   {it['id'].get('videoId')} [{sn.get('liveBroadcastContent')}]"
              f" {sn.get('publishedAt')} :: {sn.get('title')}")
