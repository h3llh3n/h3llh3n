"""python -m edu.pipeline.run all | <단계>...   각 단계는 앞 단계의 JSON 만 읽으므로 따로 다시 실행할 수 있다."""
import importlib
import subprocess
import sys

ORDER = ["validate", "script", "scenes", "subtitle", "render", "compose", "similarity", "metadata", "provenance", "thumb"]


def step(name):
    if name == "validate":
        subprocess.run([sys.executable, "-m", "edu.pipeline.validate"], check=True)
        return "통과"
    if name == "voice":
        return importlib.import_module("edu.pipeline.voice").make()
    return importlib.import_module("edu.pipeline." + {"subtitle": "voice"}.get(name, name)).run()


def main():
    names = sys.argv[1:] or ["all"]
    names = [n for n in names if not n.startswith("--")]
    for n in ORDER if names == ["all"] else names:
        print(f"[{n}] {step(n)}", flush=True)


if __name__ == "__main__":
    main()
