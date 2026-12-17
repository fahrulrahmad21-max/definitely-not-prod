"""One bug-report subject line where the reporter is obviously at fault."""

import os

SEVERITY = "[P0]"
SYMPTOM = "Prod database empty"
CONFESSION = "since I ran cleanup script definitely_not_prod.sql"
EVIDENCE = "on the server labelled PROD"

LINE = f"{SEVERITY} {SYMPTOM} {CONFESSION} {EVIDENCE}"

assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
