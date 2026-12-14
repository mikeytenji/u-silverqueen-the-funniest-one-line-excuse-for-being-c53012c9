import os
from pathlib import Path

LINE = "Sorry I'm late — my neighbour locked himself out in his dressing gown, and his only backup was a fern."


def main():
    if not 1 <= len(LINE) <= 140:
        return 1
    if not LINE.strip():
        return 1
    if chr(10) in LINE or chr(13) in LINE:
        return 1
    for ch in LINE:
        code = ord(ch)
        if code < 32 or code == 127:
            return 1
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        out_dir = Path(raw)
        if not out_dir.is_absolute():
            out_dir = Path.cwd() / out_dir
    else:
        out_dir = Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
