from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"
print("Sample and invalid input checks passed.")

sample = json.loads((root / "sample.json").read_text(encoding="utf-8"))

def run_case(data, *, error=False, encoding="utf-8"):
    with TemporaryDirectory() as directory:
        fixture = Path(directory) / "case.json"
        if isinstance(data, bytes):
            fixture.write_bytes(data)
        else:
            fixture.write_text(json.dumps(data), encoding=encoding)
        run = subprocess.run([*command, str(fixture)], cwd=root, capture_output=True, text=True)
        if error:
            assert run.returncode == 2, run
            return run.stderr
        assert run.returncode == 0, run.stderr
        return json.loads(run.stdout)


negative = run_case({"d": 13, "count": 3, "norm": -1})
assert negative["fundamental"] == {"x": "18", "y": "5"}
assert len(negative["solutions"]) == 3
assert all(int(p["x"]) ** 2 - 13 * int(p["y"]) ** 2 == -1 for p in negative["solutions"])
assert run_case({"d": 3, "count": 2, "norm": -1}) == {"d": 3, "norm": -1, "fundamental": None, "solutions": []}
assert "d must be" in run_case({"count": 2}, error=True)
print("Review regression checks passed.")
