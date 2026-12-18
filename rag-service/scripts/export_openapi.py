import json
import sys

from app.main import app

out = sys.argv[1] if len(sys.argv) > 1 else "openapi.json"
with open(out, "w") as f:
    json.dump(app.openapi(), f, indent=2)
print(f"wrote {out}")
