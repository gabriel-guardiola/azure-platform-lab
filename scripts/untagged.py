#!/usr/bin/env python3
# List Azure resources missing a required tag
import json, subprocess, sys

REQUIRED_TAG = sys.argv[1] if len(sys.argv) > 1 else "owner"

def az(*args):
    out = subprocess.run(["az", *args, "-o", "json"], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)

resources = az("resource", "list")
missing = [r for r in resources if REQUIRED_TAG not in (r.get("tags") or {})]

print(f"{len(resources)} resources, {len(missing)} missing '{REQUIRED_TAG}' tag")
for r in missing:
    print(f" - {r['name']:40} {r['type']:45} {r['resourceGroup']}")
sys.exit(1 if missing else 0)