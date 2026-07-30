import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(SCRIPT_DIR, "raw")
INDEX_PATH = os.path.join(SCRIPT_DIR, "index.tsv")


def build_index():
    rows = []
    for dirpath, _dirnames, filenames in os.walk(RAW_DIR):
        for fn in filenames:
            if not fn.endswith(".txt"):
                continue
            full = os.path.join(dirpath, fn)
            title = fn[:-4]
            size = os.path.getsize(full)
            relpath = os.path.relpath(full, SCRIPT_DIR).replace(os.sep, "/")
            rows.append((title, relpath, size))

    rows.sort(key=lambda r: r[0].lower())

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write("title\tpath\tbytes\n")
        for title, relpath, size in rows:
            f.write(f"{title}\t{relpath}\t{size}\n")

    return len(rows)


if __name__ == "__main__":
    count = build_index()
    print(f"wrote {count} rows to {INDEX_PATH}")
