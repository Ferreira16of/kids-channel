#!/usr/bin/env python3
"""Verifica o canal Official Pokémon TV e suas lives por idioma."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verificar_canais import get, canal_por_handle, lives_do_canal  # noqa: E402

for handle in ("OfficialPokémonTV", "OfficialPokemonTV"):
    canal = canal_por_handle(handle)
    print(handle, json.dumps(canal, ensure_ascii=False))
    if canal.get("channel_id"):
        lives = lives_do_canal(canal["channel_id"])
        print("lives:", json.dumps(lives, ensure_ascii=False, indent=2))
        if lives:
            ids = ",".join(l["video_id"] for l in lives)
            status, data = get("videos", {
                "part": "snippet,status,liveStreamingDetails", "id": ids})
            for v in data.get("items", []):
                sn = v["snippet"]
                print(json.dumps({
                    "video_id": v["id"],
                    "titulo": sn.get("title"),
                    "defaultLanguage": sn.get("defaultLanguage"),
                    "defaultAudioLanguage": sn.get("defaultAudioLanguage"),
                    "embeddable": v.get("status", {}).get("embeddable"),
                    "espectadores": v.get("liveStreamingDetails", {}).get(
                        "concurrentViewers"),
                    "descricao_inicio": (sn.get("description") or "")[:300],
                }, ensure_ascii=False, indent=2))
        break
