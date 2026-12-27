import sys, json
sys.path.insert(0,'ferramentas')
from verificar_canais import get, canal_por_handle
from datetime import datetime, timezone
agora=datetime.now(timezone.utc)
res=[]
for h in sys.argv[1:]:
    c=canal_por_handle(h)
    if not c.get("channel_id"): print(h,"NAO RESOLVEU"); continue
    st,d=get("playlistItems",{"part":"contentDetails","playlistId":"UU"+c["channel_id"][2:],"maxResults":50})
    ids=[i["contentDetails"]["videoId"] for i in d.get("items",[])]
    lives=[]
    if ids:
        st2,det=get("videos",{"part":"snippet,status,liveStreamingDetails","id":",".join(ids)})
        for v in det.get("items",[]):
            if v["snippet"].get("liveBroadcastContent")=="live":
                ld=v.get("liveStreamingDetails",{}); ini=ld.get("actualStartTime")
                dias=round((agora-datetime.fromisoformat(ini.replace("Z","+00:00"))).total_seconds()/86400,1) if ini else "?"
                lives.append({"video_id":v["id"],"titulo":v["snippet"]["title"],"embed":v["status"]["embeddable"],"dias":dias,"vendo":ld.get("concurrentViewers")})
    c["lives_recentes"]=lives; res.append(c)
    print(h,"|",c["nome"],"|",c["inscritos"],"| lives:",len(lives),[(l["video_id"],l["embed"],l["dias"],l["vendo"],l["titulo"][:50]) for l in lives])
json.dump(res,open("ferramentas/dados/conferencia-lista.json","w"),ensure_ascii=False,indent=1)
