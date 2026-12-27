#!/usr/bin/env python3
"""Verifica os canais da TV Infantil na YouTube Data API v3 (só leitura).

Para cada @handle: resolve nome/ID/avatar do canal, procura live atual
(search eventType=live) e confere se a live permite embed.
Usa a credencial registrada custom.youtube via surrogate; nenhum segredo
é lido, impresso ou guardado.
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request  # noqa: E402

CREDENTIAL = "custom.youtube"
ALLOWED_HOSTS = ["www.googleapis.com", "youtube.googleapis.com"]
API = "https://www.googleapis.com/youtube/v3"

HANDLES = [
    "Ben10Brasil", "UrsossemCursobr", "HoradeAventuraBrasil", "Clarenciobr",
    "AsMeninasSuperpoderosasBR", "stevenuniversobr",
    "oincrivelmundodegumball5598", "BRCartoonNetworkvideos", "PicaPau",
    "blueyportuguesbrasil-canal", "Miraculous_Ladybug_Brasil",
    "TaDaBoomBRAZIL", "DiscoveryKidsBR", "TalkingFriendsBR",
]
VIDEO_SOLTO = "dSr19uee_Vk"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


OPENER = urllib.request.build_opener(NoRedirect())


def get(path, params):
    url = f"{API}/{path}?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, method="GET")
    add_surrogate_to_request(req, CREDENTIAL, allowed_hosts=ALLOWED_HOSTS)
    try:
        with OPENER.open(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        return exc.code, {"error_body": body[:400]}


def canal_por_handle(handle):
    status, data = get("channels", {
        "part": "snippet,statistics", "forHandle": f"@{handle}"})
    items = data.get("items") or []
    if status != 200 or not items:
        return {"handle": handle, "erro": f"HTTP {status}", "detalhe": data}
    it = items[0]
    sn = it["snippet"]
    thumbs = sn.get("thumbnails", {})
    return {
        "handle": handle,
        "channel_id": it["id"],
        "nome": sn.get("title"),
        "custom_url": sn.get("customUrl"),
        "avatar": (thumbs.get("high") or thumbs.get("medium") or {}).get("url"),
        "inscritos": it.get("statistics", {}).get("subscriberCount"),
    }


def canal_por_id(channel_id):
    status, data = get("channels", {
        "part": "snippet,statistics", "id": channel_id})
    items = data.get("items") or []
    if status != 200 or not items:
        return {"erro": f"HTTP {status}"}
    it = items[0]
    sn = it["snippet"]
    thumbs = sn.get("thumbnails", {})
    return {
        "channel_id": it["id"],
        "nome": sn.get("title"),
        "custom_url": sn.get("customUrl"),
        "avatar": (thumbs.get("high") or thumbs.get("medium") or {}).get("url"),
        "inscritos": it.get("statistics", {}).get("subscriberCount"),
    }


def lives_do_canal(channel_id, nome_canal=None):
    status, data = get("search", {
        "part": "snippet", "channelId": channel_id, "eventType": "live",
        "type": "video", "maxResults": 25})
    if status != 200:
        return {"erro": f"HTTP {status}", "detalhe": data}
    if not data.get("items"):
        # a busca por channelId às vezes volta vazia com live no ar
        # (Discovery Kids, Miraculous, Ursos e Adult Swim em 27/12/2026);
        # busca pelo nome e fica só com o que é do canal mesmo
        nome = nome_canal or canal_por_id(channel_id).get("nome")
        if nome:
            st2, d2 = get("search", {
                "part": "snippet", "q": f"{nome} ao vivo",
                "eventType": "live", "type": "video", "maxResults": 25,
                "relevanceLanguage": "pt", "regionCode": "BR"})
            if st2 == 200:
                data = {"items": [i for i in d2.get("items", [])
                                  if i["snippet"]["channelId"] == channel_id]}
    lives = []
    for it in data.get("items", []):
        vid = it["id"].get("videoId")
        sn = it["snippet"]
        thumbs = sn.get("thumbnails", {})
        lives.append({
            "video_id": vid,
            "titulo": sn.get("title"),
            "thumb": (thumbs.get("high") or thumbs.get("medium") or {}).get("url"),
        })
    if lives:
        ids = ",".join(l["video_id"] for l in lives)
        st2, det = get("videos", {
            "part": "status,liveStreamingDetails,snippet", "id": ids})
        by_id = {v["id"]: v for v in det.get("items", [])}
        for live in lives:
            v = by_id.get(live["video_id"], {})
            live["embeddable"] = v.get("status", {}).get("embeddable")
            live["privacy"] = v.get("status", {}).get("privacyStatus")
            live["live_broadcast_content"] = v.get("snippet", {}).get(
                "liveBroadcastContent")
            live["espectadores"] = v.get("liveStreamingDetails", {}).get(
                "concurrentViewers")
    return lives


def main():
    resultado = {"video_solto": None, "canais": []}

    status, data = get("videos", {
        "part": "snippet,status,liveStreamingDetails", "id": VIDEO_SOLTO})
    items = data.get("items") or []
    if status == 200 and items:
        v = items[0]
        sn = v["snippet"]
        resultado["video_solto"] = {
            "video_id": VIDEO_SOLTO,
            "titulo": sn.get("title"),
            "channel_id": sn.get("channelId"),
            "channel_title": sn.get("channelTitle"),
            "live_broadcast_content": sn.get("liveBroadcastContent"),
            "embeddable": v.get("status", {}).get("embeddable"),
            "espectadores": v.get("liveStreamingDetails", {}).get(
                "concurrentViewers"),
        }
        canal = canal_por_id(sn["channelId"])
        canal["origem"] = f"video {VIDEO_SOLTO}"
        handle = (canal.get("custom_url") or "").lstrip("@")
        canal["handle"] = handle or None
        canal["lives"] = lives_do_canal(canal["channel_id"])
        resultado["canais"].append(canal)
    else:
        resultado["video_solto"] = {"erro": f"HTTP {status}", "detalhe": data}

    for handle in HANDLES:
        canal = canal_por_handle(handle)
        if canal.get("channel_id"):
            canal["lives"] = lives_do_canal(canal["channel_id"])
        resultado["canais"].append(canal)
        print(f"ok @{handle}: {canal.get('nome')} "
              f"lives={len(canal.get('lives') or [])}", file=sys.stderr)

    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
