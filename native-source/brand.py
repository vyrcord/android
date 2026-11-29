from pathlib import Path
import re

# Keep upstream URLs, licensing notices, protocol identifiers and compatibility classes intact.
for prefix in ("android/installer/app/src/main", "android/loader/app/src/main", "bundle/src"):
    for path in Path(prefix).rglob("*"):
        if path.suffix not in {".kt", ".xml", ".json", ".ts", ".tsx"}:
            continue
        original = path.read_text(encoding="utf-8")
        output = []
        for line in original.splitlines(keepends=True):
            if re.search(r"copyright|SPDX", line, re.I):
                output.append(line)
                continue
            parts = re.split(r'(https?://[^\s"\x27<>]+)', line)
            for index in range(0, len(parts), 2):
                parts[index] = re.sub(r"\bEndcord\b", "Vyrcord", parts[index])
            output.append("".join(parts))
        branded = "".join(output)
        if branded != original:
            path.write_text(branded, encoding="utf-8")
