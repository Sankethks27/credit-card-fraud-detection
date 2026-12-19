"""Record a manual local smoke test only after the user actually completes it."""
from pathlib import Path
import hashlib
import csv
import json
from datetime import datetime, timezone
ROOT = Path(__file__).resolve().parents[1]
def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()
def read(name):
    return json.loads((ROOT/name).read_text(encoding="utf-8-sig"))
def write(name, data):
    path = ROOT / name
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=4, allow_nan=False)+"\n", encoding="utf-8")
    temp.replace(path)
def main():
    summary_path = "reports/202_day9_summary.json"
    status_path = "reports/200_day9_deployment_status.json"
    summary, status = read(summary_path), read(status_path)
    if summary["status"] != "Completed" or summary["validation"]["failed_checks"] != 0:
        raise SystemExit("Run Day 9 notebook successfully first.")
    if summary["validation"]["total_checks"] != summary["validation"]["passed_checks"]:
        raise SystemExit("Validation incomplete.")
    if status["release_route"] != "local" or status["cloud_deployed"] or status["cloud_authorized"]:
        raise SystemExit("Unexpected deployment status; review before continuing.")
    for name, digest in summary["verified_files"].items():
        if sha(ROOT/name) != digest:
            raise SystemExit(f"Verified file changed: {name}. Re-run notebook.")
    print("Verify all five pages, synthetic single and batch predictions, and output download at http://127.0.0.1:8501/")
    if input("Have you personally verified all these local functions? Type YES: ").strip() != "YES":
        raise SystemExit("Manual verification was not recorded.")
    status.update(local_manual_verified=True, local_url="http://127.0.0.1:8501/", verified_at=datetime.now(timezone.utc).isoformat(), cloud_deployed=False, status_note="Local browser verification attested by user; external hosting not authorized")
    summary["deployment"] = status
    checklist = ROOT / "reports/197_day9_manual_verification_checklist.csv"
    with checklist.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or set(rows[0]) != {"item","status"}:
        raise SystemExit("Manual checklist is missing or invalid.")
    temp = checklist.with_suffix(".tmp")
    with temp.open("w",encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["item","status"])
        writer.writeheader()
        writer.writerows({"item":r["item"],"status":"Manually verified (user attestation)"} for r in rows)
    temp.replace(checklist)
    write(status_path, status)
    write(summary_path, summary)
    print("Local manual verification recorded. Cloud deployment remains false.")
if __name__ == "__main__":
    main()
