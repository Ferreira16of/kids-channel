#!/usr/bin/env python3
"""Confere candidatos sem gastar busca: canal + vídeos recentes + live no meio."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verificar_canais import get, canal_por_handle

HANDLES = """littleangelbrasil Bebefinn_Portuguese pinkfong_portuguese OShowDaLuna
danieltigreemportugues-9story leothetruckinportuguese nickelodeonemportugues
wbkidsbrasil larvatuba sunnybunnies shaunocarneirooficial mrbean morphlebrasil
gatogalactico zigesharko oggy oddbodsbrasil galinhapintadinha MundoBita
turmadamonica CoComelonBR palavracantada bingportuguesbrasil robocarpoli_bp
BarbieBrasil pollypocketbrasil MonsterHighBrazil thomaseseusamigos
pawpatrolportuguesbrasil ossmurfsbrasil caillouportuguesewildbrain
teletubbiesportuguesbrasil bobesponjaemportugues vila_sesamo PeixonauTube
wolfooemportuguesoficial babybuspt vladandnikiport dianaromaprt likenastya_prt
HotWheelsPortuguês alvinnneosesquilos-w5o tayoportuguese""".split()

resultado = []
for h in HANDLES:
    c = canal_por_handle(h)
    if not c.get("channel_id"):
        print(h, "NAO RESOLVEU"); continue
    uploads = "UU" + c["channel_id"][2:]
    st, d = get("playlistItems", {"part": "contentDetails", "playlistId": uploads, "maxResults": 50})
    ids = [i["contentDetails"]["videoId"] for i in d.get("items", [])]
    lives = []
    if ids:
        st2, det = get("videos", {"part": "snippet,status,liveStreamingDetails", "id": ",".join(ids)})
        for v in det.get("items", []):
            if v["snippet"].get("liveBroadcastContent") == "live":
                lives.append({"video_id": v["id"], "titulo": v["snippet"]["title"],
                              "embed": v["status"]["embeddable"],
                              "inicio": v.get("liveStreamingDetails", {}).get("actualStartTime"),
                              "vendo": v.get("liveStreamingDetails", {}).get("concurrentViewers")})
    c["lives_recentes"] = lives
    resultado.append(c)
    print(f"{h} | {c['nome']} | inscritos {c['inscritos']} | lives recentes: {len(lives)}",
          [(l["video_id"], l["embed"], l["vendo"]) for l in lives])
json.dump(resultado, open("ferramentas/dados/candidatos-2026-12-27.json", "w"), ensure_ascii=False, indent=1)
