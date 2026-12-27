#!/usr/bin/env python3
"""O que cada canal da grade está passando agora: título da live atual."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verificar_canais import get

html=open("site/index.html",encoding="utf-8").read()
padrao=re.compile(r'\{n:(\d+),\s*nome:"([^"]+)",\s*canal:"([^"]+)"[^}]*?channelId:"([^"]+)"(?:,\s*videoId:"([^"]+)")?',re.S)
grade=[(int(n),nome,canal,cid,vid or None) for n,nome,canal,cid,vid in padrao.findall(html) if int(n)<90]
# videoIds da grade em lote
vids=[v for *_,v in grade if v]
titulos={}
for i in range(0,len(vids),50):
    st,d=get("videos",{"part":"snippet,liveStreamingDetails","id":",".join(vids[i:i+50])})
    for v in d.get("items",[]):
        titulos[v["id"]]=(v["snippet"]["title"], v["snippet"].get("liveBroadcastContent"))
resultado=[]
for n,nome,canal,cid,vid in grade:
    if vid and vid in titulos:
        titulo,estado=titulos[vid]
    else:
        # canal sem videoId: live mais recente nos uploads
        st,d=get("playlistItems",{"part":"contentDetails","playlistId":"UU"+cid[2:],"maxResults":50})
        ids=[i["contentDetails"]["videoId"] for i in d.get("items",[])]
        titulo,estado="(live antiga, fora dos uploads recentes)","?"
        if ids:
            st2,det=get("videos",{"part":"snippet","id":",".join(ids)})
            for v in det.get("items",[]):
                if v["snippet"].get("liveBroadcastContent")=="live":
                    titulo,estado=v["snippet"]["title"],"live"; break
    resultado.append({"n":n,"nome":nome,"canal":canal,"video_id":vid,"titulo_live":titulo,"estado":estado})
    print(f"{n:>2} {nome} | {estado} | {titulo[:80]}")
json.dump(resultado,open("ferramentas/dados/auditoria-grade-2026-12-27.json","w"),ensure_ascii=False,indent=1)
