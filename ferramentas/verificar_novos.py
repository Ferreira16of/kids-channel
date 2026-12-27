#!/usr/bin/env python3
"""Verifica canais novos da TV Infantil passados por handle na linha de comando."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verificar_canais import canal_por_handle, lives_do_canal  # noqa: E402

for handle in sys.argv[1:]:
    canal = canal_por_handle(handle)
    if canal.get("channel_id"):
        canal["lives"] = lives_do_canal(canal["channel_id"])
    print(json.dumps(canal, ensure_ascii=False, indent=2))
