"""업로드 일정. 하루 1편(한국 시간 08:00), 과목은 날마다 바뀐다.

python -m edu.pipeline.schedule [날짜 수]   앞으로 채워야 할 자리를 보여 준다
미리 비공개로 올리고 YouTube 의 예약 공개(publishAt)로 정해진 시각에 공개한다.
"""
import json
import sys
from datetime import date, datetime, time, timedelta, timezone

from .common import ROOT, stop

KST = timezone(timedelta(hours=9))
SUBJECTS = ["경제", "과학", "철학", "국어", "수학", "AI", "메카트로닉스공학"]
START = date(2026, 12, 28)                      # 이날이 경제
ONE_A_DAY = date(2026, 12, 29)                  # 이날부터 하루 1편, 그 전에는 2편
FILE = ROOT / "schedule.json"                   # {"2026-12-28 18:00": "bank-interest", ...}


def hours(day):
    return (8,) if day >= ONE_A_DAY else (8, 18)


def subject(day):
    return SUBJECTS[(day - START).days % len(SUBJECTS)]


def plan():
    return json.loads(FILE.read_text("utf-8")) if FILE.exists() else {}


def when(slot):
    return datetime.strptime(slot, "%Y-%m-%d %H:%M").replace(tzinfo=KST)


def publish_at(video):
    slot = next((s for s, v in plan().items() if v == video), None)
    return when(slot).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if slot else None


def check():
    p = plan()
    e = [f"정해진 시각이 아님: {s}" for s in p if when(s).hour not in hours(when(s).date()) or when(s).minute]
    return e + [f"두 번 들어간 영상: {v}" for v in set(p.values()) if list(p.values()).count(v) > 1]


def empty(days, now=None):
    now = now or datetime.now(KST)
    out = []
    for i in range(days):
        d = now.date() + timedelta(days=i)
        for h in hours(d):
            t = datetime.combine(d, time(h), KST)
            if t > now + timedelta(minutes=30) and t.strftime("%Y-%m-%d %H:%M") not in plan():
                out.append((t.strftime("%Y-%m-%d %H:%M"), subject(d)))
    return out


def main():
    stop(check(), "일정")
    for s, v in sorted(plan().items()):
        print(s, subject(when(s).date()), v)
    for s, sub in empty(int(sys.argv[1]) if len(sys.argv) > 1 else 3):
        print(s, sub, "(비어 있음)")


if __name__ == "__main__":
    main()
