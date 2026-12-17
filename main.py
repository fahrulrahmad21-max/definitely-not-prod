LINE = "[P0] Prod database empty since I ran cleanup script definitely_not_prod.sql on the server labelled PROD"

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
