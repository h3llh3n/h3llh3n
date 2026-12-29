"""python -m shorts_factory.slot <shorts|longform|health>  다음 공개 시각을 출력한다. 그 시각의 영상이 이미 있으면 빈 줄.

GitHub 예약 실행은 몇 시간씩 늦기도 한다. 그래서 미리 만들어 비공개로 올려 두고, YouTube 가 정해진 시각에 공개하게 한다.
"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ZONE, HOUR, MINUTE = ZoneInfo("Europe/Budapest"), 8, 0     # 헝가리 시각 오전 8시. 한국 시각 겨울 16시, 서머타임 15시
ROOT = Path(__file__).parent.parent
STATES = {"shorts": ROOT / "shorts_factory/state/published.json", "longform": ROOT / "longform/published.json",
          "health": ROOT / "health/published.json"}


def upcoming(now, margin=timedelta(minutes=45)):
    """만들고 올릴 여유(margin)가 남은 가장 가까운 공개 시각."""
    t = now.astimezone(ZONE).replace(hour=HOUR, minute=MINUTE, second=0, microsecond=0)
    while t.astimezone(timezone.utc) < now + margin:
        t += timedelta(days=1)              # 현지 시각으로 하루를 더해 서머타임이 바뀌어도 8시를 지킨다
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def taken(state, at):
    """그날 공개할 영상이 이미 있는지. 날짜로 비교해 공개 시각을 바꾼 날에도 겹치지 않는다."""
    return any(v.get("publish_at", "")[:10] == at[:10] and v["status"] != "failed" for v in state.values())


def requested():
    """이번 실행에서 예약 공개할 시각. 없거나 이미 지났으면 None (바로 공개)."""
    at = os.environ.get("PUBLISH_AT")
    if at and datetime.fromisoformat(at) > datetime.now(timezone.utc) + timedelta(minutes=2):
        return at


def apply(body):
    """업로드 정보에 예약 공개 시각을 넣는다."""
    at = requested()
    if at and body["status"]["privacyStatus"] == "public":
        return body | {"status": body["status"] | {"privacyStatus": "private", "publishAt": at}}
    return body


def note():
    """기록에 남길 공개 시각."""
    at = os.environ.get("PUBLISH_AT")
    return {"publish_at": at} if at else {}


if __name__ == "__main__":
    p = STATES[sys.argv[1]]
    at = upcoming(datetime.now(timezone.utc))
    print("" if taken(json.loads(p.read_text("utf-8")) if p.exists() else {}, at) else at)
