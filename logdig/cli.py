import argparse, csv, logging
from pathlib import Path
from .core import scan

def main():
    ap = argparse.ArgumentParser(description="Log digest: count pattern per date.")
    ap.add_argument("path", type=Path, help="ログの親ディレクトリ")
    ap.add_argument("-p", "--pattern", default="ERROR", help="抽出する正規表現")
    ap.add_argument("--ext", default="log", help="対象拡張子（空=全ファイル）")
    ap.add_argument("-o", "--out", type=Path, default=Path("out.csv"))
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="[%(levelname)s] %(message)s")

    counts = scan(args.path, args.pattern, args.ext)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["date", "hits"])
        for d, c in sorted(counts.items()):
            w.writerow([d, c])
    logging.info("wrote %s (%d rows)", args.out, len(counts))

if __name__ == "__main__":
    main()