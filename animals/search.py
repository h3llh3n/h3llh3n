"""Pexels 에서 주제에 맞는 영상 후보를 찾는다: python -m animals.search <주제>

키는 PEXELS_API_KEY 에서만 읽고 어디에도 남기지 않는다. 결과에는 출처와 제작자를 함께 적는다.
"""
import json
import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).parent
URL = "https://api.pexels.com/v1/videos/search"
MIN_SECONDS, MAX_SECONDS, MIN_SHORT_SIDE = 5, 60, 1080


def pick_file(v):
    """짧은 변이 1080 이상인 mp4 중 가장 작은 것"""
    ok = [f for f in v.get("video_files", []) if f.get("file_type") == "video/mp4"
          and min(f.get("width") or 0, f.get("height") or 0) >= MIN_SHORT_SIDE]
    return min(ok, key=lambda f: f["width"] * f["height"], default=None)


def candidate(v):
    f = pick_file(v)
    if not f or not MIN_SECONDS <= v["duration"] <= MAX_SECONDS:
        return None
    return {"id": v["id"], "page": v["url"], "creator": v["user"]["name"], "creator_url": v["user"]["url"],
            "seconds": v["duration"], "width": f["width"], "height": f["height"], "file": f["link"], "preview": v["image"]}


def search(query, key, orientation, get=requests.get):
    r = get(URL, params={"query": query, "per_page": 20, "orientation": orientation}, headers={"Authorization": key}, timeout=30)
    if not r.ok:
        raise SystemExit(f"Pexels 검색 실패: HTTP {r.status_code}")      # 주소나 헤더는 찍지 않는다
    return r.json()["videos"]


def run(topic, key, get=requests.get):
    t, out = json.loads((ROOT / "topics" / f"{topic}.json").read_text("utf-8")), []
    for it in t["items"]:
        seen = {}
        for o in ("portrait", "landscape"):         # 세로 영상을 먼저
            for q in it["queries"]:
                for v in search(q, key, o, get):
                    if (c := candidate(v)) and c["id"] not in seen:
                        seen[c["id"]] = c
        out.append({"rank": it["rank"], "name": it["name"], "candidates": list(seen.values())[:24]})
    return out


def main():
    topic, key = sys.argv[1], os.environ.get("PEXELS_API_KEY", "").strip()
    if not key:
        raise SystemExit("PEXELS_API_KEY 가 등록되지 않았습니다")
    found = run(topic, key)
    p = ROOT / "candidates" / f"{topic}.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n", "utf-8")
    for x in found:
        print(x["rank"], x["name"], len(x["candidates"]))


if __name__ == "__main__":
    main()
