"""영어 기본 영상 + 한국어 더빙과 자막.

원래 대본은 한국어로 두고, 영어는 같은 순서의 줄로 따로 적는다(예: longform/en/이름.txt).
  python -m bilingual lines <longform|health|shorts> <이름>    영어로 옮길 한국어 줄을 순서대로 보여 준다
  python -m bilingual stamp <종류> <이름>                      영어 파일에 원문 확인값을 적는다
  python -m bilingual check <종류> <이름>                      빠진 줄이 없는지, 길이가 맞는지 확인한다

영어 파일 형식: [check] 확인값 / [title] / [description] / [tags] / [lines] 아래에 한 줄에 하나씩.
"""
import hashlib
import re
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MAX_SPEED = 1.15                        # 한국어가 길 때 이만큼까지만 빠르게 읽는다. 그래도 길면 장면을 늘린다
HANGUL = re.compile(r"[가-힣ㄱ-ㅎㅏ-ㅣ]")


def korean(s):
    return isinstance(s, str) and bool(HANGUL.search(s))


def texts(x, out=None):
    """들어 있는 한국어 글을 나온 순서대로, 겹치지 않게."""
    out = {} if out is None else out
    if korean(x):
        out[x] = 1
    elif isinstance(x, dict):
        for v in x.values():
            texts(v, out)
    elif isinstance(x, (list, tuple)):
        for v in x:
            texts(v, out)
    return list(out)


def swap(x, table):
    if korean(x):
        return table[x]
    if isinstance(x, dict):
        return {k: swap(v, table) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return type(x)(swap(v, table) for v in x)
    return x


def stamp(lines):
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()[:12]


def read(path):
    out, now = {}, None
    for l in Path(path).read_text("utf-8").splitlines():
        if m := re.match(r"^\[(check|title|description|tags|lines)\]\s*(.*)$", l):
            now = m[1]
            out[now] = [m[2]] if m[2] else []
        elif now:
            out[now].append(l)
    out["lines"] = [l for l in out["lines"] if l.strip()]
    out["description"] = "\n".join(out.get("description", [])).strip()
    out["title"], out["check"] = " ".join(out["title"]).strip(), " ".join(out.get("check", [])).strip()
    out["tags"] = [t.strip() for t in ",".join(out.get("tags", [])).split(",") if t.strip()]
    return out


def table(path, source):
    """한국어 → 영어. 원문이 바뀌었거나 줄 수가 다르면 멈춘다 (엉뚱한 문장이 읽히지 않게)."""
    en = read(path)
    if len(en["lines"]) != len(source):
        raise ValueError(f"{path}: 영어 {len(en['lines'])}줄, 한국어 {len(source)}줄")
    if en["check"] != stamp(source):
        raise ValueError(f"{path}: 한국어 원문이 바뀌었습니다. 영어를 고친 뒤 python -m bilingual stamp 를 실행하세요")
    if bad := [l for l in en["lines"] + [en["title"], en["description"]] if korean(l)]:
        raise ValueError(f"{path}: 영어에 한글이 남았습니다: {bad[0]}")
    return dict(zip(source, (l.replace("\\n", "\n") for l in en["lines"]))), en


# ---- 소리
def slot(en, ko):
    """두 말이 모두 들어가는 시간(초)."""
    return max(en, ko / MAX_SPEED)


def squeeze(v, sr, seconds):
    """높낮이는 그대로 두고 seconds 안에 들어오게 조금 빠르게 한다."""
    k = len(v) / sr / seconds
    if k <= 1.005:
        return v
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"atempo={min(k, 1.3):.4f}", "-f", "f32le", "-"],
                         input=np.asarray(v, np.float32).tobytes(), stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.float32)


def encode_dub(wav, out, loud):
    """스튜디오에 올릴 더빙 파일. 영상과 길이가 같다."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", f"loudnorm=I={loud}:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-b:a", "192k", str(out)], check=True)


# ---- 자막
def pieces(text, limit):
    """자막 한 화면 길이로 나눈다."""
    out = []
    for s in re.split(r"(?<=[.?!…])\s+", text.strip()):
        cur = ""
        for w in s.split():
            if cur and (len(cur) + len(w) + 1 > limit or (cur[-1] in ",;:" and len(cur) > limit * .55)):
                out.append(cur)
                cur = ""
            cur = (cur + " " + w).strip()
        if cur:
            out.append(cur)
    return out


def srt(rows, limit):
    """rows: [(시작, 길이, 글)]"""
    clock = lambda t: "{:02d}:{:02d}:{:02d},{:03d}".format(*(lambda m: (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000))(round(t * 1000)))
    out = []
    for a, d, text in rows:
        ps = pieces(text, limit)
        n = sum(map(len, ps))
        for p in ps:
            e = a + d * len(p) / n
            d_ = max(e, a + .3)
            out.append(f"{len(out) + 1}\n{clock(a)} --> {clock(d_)}\n{p}\n")
            a, d, n = e, d - d * len(p) / n, n - len(p)
    return "\n".join(out)


def write_srt(stem, en, ko):
    Path(f"{stem}.en.srt").write_text(srt(en, 74), "utf-8")
    Path(f"{stem}.ko.srt").write_text(srt(ko, 38), "utf-8")
