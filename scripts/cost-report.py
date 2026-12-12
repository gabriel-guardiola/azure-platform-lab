#!/usr/bin/env python3
import json, subprocess
from collections import Counter
res = json.loads(subprocess.run(["az","resource","list","-o","json"],
                capture_output=True, text=True, check=True).stdout)
by_type = Counter(r["type"] for r in res)
by_rg = Counter(r["resourceGroup"] for r in res)
print("By type:"); [print(f" {n:3} {t}") for t, n in by_type.most_common()]
print("By resource group:"); [print(f" {n:3} {g}") for g, n in by_rg.most_common()]