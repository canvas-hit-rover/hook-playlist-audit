import gzip, sys
dry_run = "-n" in sys.argv
path = [a for a in sys.argv[1:] if a != "-n"][0]
ok = bad = 0
with gzip.open(path, "rt", encoding="utf-8") as fh:
    for line in fh:
        if line.strip().endswith(".m3u"):
            ok += 1
        elif line.strip():
            bad += 1
print(f"dry_run={int(dry_run)} valid={ok} skipped={bad}")