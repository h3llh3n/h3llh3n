"""python -m mystery.schedule [날짜 수]   하루 1편, 한국 시간 07:00 에 공개한다. 비어 있는 자리를 보여 준다.

미국 동부의 저녁 5시(겨울), 서부의 오후 2시다. 비공개로 올리고 YouTube 예약 공개로 연다. 쇼츠는 긴 영상보다 한 시간 뒤에 연다."""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

KST, HOUR = timezone(timedelta(hours=9)), 7
FILE = Path(__file__).parent / "schedule.json"      # {"2027-01-01": "dyatlov_en", ...}


def plan(): return json.loads(FILE.read_text("utf-8")) if FILE.exists() else {}
def when(day): return datetime.strptime(day, "%Y-%m-%d").replace(hour=HOUR, tzinfo=KST)


def publish_at(sid):
    short = sid.endswith("_short"); long = sid.removesuffix("_short") + "_en" if short else sid
    day = next((d for d, v in plan().items() if v == long), None)
    return when(day) + timedelta(hours=short) if day else None


def empty(days, now=None):
    now = now or datetime.now(KST); ds = [(now + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(days + 1)]
    return [d for d in ds if d not in plan() and when(d) > now + timedelta(minutes=30)][:days]


if __name__ == "__main__":
    for d, v in sorted(plan().items()): print(d, f"{HOUR:02d}:00", v)
    for d in empty(int(sys.argv[1]) if len(sys.argv) > 1 else 2): print(d, f"{HOUR:02d}:00", "(비어 있음)")
