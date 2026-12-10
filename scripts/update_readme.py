import os
import json
from pathlib import Path
from urllib.request import Request, urlopen

try:
    request = Request(
        os.environ["AOC_JSON_URL"],
        headers={"User-Agent": "AMXstar README updater"}
    )

    with urlopen(request, timeout=30) as response:
        data = json.load(
            response,
            object_hook=lambda d: {
                k.lower(): v for k, v in d.items()
            }
        )

    member = data["members"][str(data["owner_id"])]
    completed = member["completion_day_level"]

except Exception:
    raise SystemExit("Unable to read Advent of Code JSON") from None

readme = Path("README.md")
lines = readme.read_text(encoding="utf-8-sig").splitlines()

for i, line in enumerate(lines):

    if not line.startswith("|"):
        continue

    columns = line.split("|")

    if len(columns) != 6:
        continue

    day = columns[1].strip()

    if not day.isdigit():
        continue

    day = int(day)

    if not 1 <= day <= 12:
        continue

    stars = len(completed.get(str(day), {}))

    if stars:
        columns[3] = " " + "\u2b50" * stars + " "

        if "Coming Soon" in columns[2]:
            columns[2] = f" [Day {day}](https://adventofcode.com/2026/day/{day}) "

    if Path(f"d-{int(day):02d}").is_dir():
        columns[4] = f" [Python](./d-{int(day):02d}/) "

    lines[i] = "|".join(columns)

readme.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("README updated successfully")
