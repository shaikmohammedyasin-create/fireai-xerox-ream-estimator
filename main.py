"""A4 paper usage summary for the Sri Lakshmi Xerox fieldwork sample.

The program reports what the handwritten one-hour sample supports. It does not
turn that short evening sample into a full-day forecast or an automatic reorder
recommendation.
"""

import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

DATA_FILE = Path(__file__).with_name("data.csv")
SHEETS_PER_REAM = 500
OBSERVATION_WINDOW_HOURS = 1.0  # The handwritten log is headed 6:30 PM–7:30 PM.
A4_JOB_TYPES = {"photocopy", "colour printing", "color printing", "printing"}
NON_A4_JOB_TYPES = {"other", "scanning", "scan", "pvc card"}
DOUBLE_SIDED_VALUES = {"double", "duplex", "2", "both", "double-sided"}
SINGLE_SIDED_VALUES = {"single", "single-sided", "1"}
REQUIRED_COLUMNS = {
    "job_id", "time", "job_type", "pages_per_copy", "copies",
    "sided", "price_rs", "wait_min", "notes",
}


def parse_time_to_minutes(value: str) -> int | None:
    value = (value or "").strip()
    if not value:
        return None
    parts = value.split(":")
    if len(parts) != 2:
        raise ValueError(f"invalid time '{value}' (expected HH:MM)")
    try:
        hour, minute = map(int, parts)
    except ValueError as exc:
        raise ValueError(f"invalid time '{value}' (expected HH:MM)") from exc
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(f"invalid time '{value}'")
    return hour * 60 + minute


def physical_sheets_for_job(pages: int, copies: int, sided: str, job_type: str) -> int:
    kind = job_type.strip().lower()
    side = sided.strip().lower()
    if kind in NON_A4_JOB_TYPES:
        return 0
    if kind not in A4_JOB_TYPES:
        raise ValueError(f"unrecognised job_type '{job_type}'")
    if side in DOUBLE_SIDED_VALUES:
        sheets_per_copy = math.ceil(pages / 2)
    elif side in SINGLE_SIDED_VALUES:
        sheets_per_copy = pages
    else:
        raise ValueError(f"unrecognised sided value '{sided}'")
    return sheets_per_copy * copies


def load_jobs(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")

    jobs = []
    skipped = []
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV is empty or has no header row")
        missing = REQUIRED_COLUMNS.difference(reader.fieldnames)
        if missing:
            raise ValueError("CSV is missing required column(s): " + ", ".join(sorted(missing)))

        for line_number, row in enumerate(reader, start=2):
            try:
                job_id = (row.get("job_id") or "").strip()
                if not job_id:
                    raise ValueError("job_id is blank")
                job_type = (row.get("job_type") or "").strip()
                pages = int((row.get("pages_per_copy") or "").strip())
                copies = int((row.get("copies") or "").strip())
                if pages <= 0 or copies <= 0:
                    raise ValueError("pages_per_copy and copies must be positive integers")

                sided = (row.get("sided") or "").strip()
                sheets = physical_sheets_for_job(pages, copies, sided, job_type)
                price_text = (row.get("price_rs") or "").strip()
                price = float(price_text) if price_text else 0.0
                if not math.isfinite(price) or price < 0:
                    raise ValueError("price_rs must be a non-negative number")

                time_text = (row.get("time") or "").strip()
                minute_of_day = parse_time_to_minutes(time_text)
                jobs.append({
                    "job_id": job_id,
                    "job_type": job_type,
                    "sheets": sheets,
                    "price": price,
                    "time": minute_of_day,
                })
            except (TypeError, ValueError) as exc:
                skipped.append((line_number, str(exc)))
    return jobs, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarise observed A4 paper use from data.csv.")
    parser.add_argument("--data", type=Path, default=DATA_FILE, help="Path to the transaction CSV")
    args = parser.parse_args()

    try:
        jobs, skipped = load_jobs(args.data)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

    print("Sri Lakshmi Xerox — A4 Paper Usage Summary")
    print("=" * 46)
    print(f"Valid jobs                 : {len(jobs)}")
    print(f"Rows skipped               : {len(skipped)}")
    for line_number, reason in skipped:
        print(f"  CSV line {line_number}: {reason}")

    if not jobs:
        print("No valid transaction rows are available to analyse.")
        return 0

    total_sheets = sum(job["sheets"] for job in jobs)
    non_a4_jobs = sum(job["sheets"] == 0 for job in jobs)
    total_charges = sum(job["price"] for job in jobs)
    print(f"Non-A4 / zero-sheet jobs   : {non_a4_jobs}")
    print(f"Physical A4 sheets         : {total_sheets} ({total_sheets / SHEETS_PER_REAM:.3f} reams)")
    print(f"Recorded job charges       : Rs {total_charges:.2f}")
    print(f"Observed log window        : {OBSERVATION_WINDOW_HOURS:.1f} hour (6:30 PM–7:30 PM)")
    print(f"Sample-window sheet rate   : {total_sheets / OBSERVATION_WINDOW_HOURS:.0f} sheets/hour")

    timed_jobs = [job for job in jobs if job["time"] is not None]
    if timed_jobs:
        bucket_sheets = defaultdict(int)
        bucket_jobs = defaultdict(int)
        for job in timed_jobs:
            minute = job["time"]
            start = (minute // 30) * 30
            end = (start + 30) % (24 * 60)
            label = f"{start // 60:02d}:{start % 60:02d}–{end // 60:02d}:{end % 60:02d}"
            bucket_sheets[label] += job["sheets"]
            bucket_jobs[label] += 1
        peak = max(bucket_sheets, key=bucket_sheets.get)
        print(f"Busiest recorded 30-min slot: {peak} ({bucket_sheets[peak]} sheets, {bucket_jobs[peak]} jobs)")
    else:
        print("Busiest 30-minute slot     : Not available; the source log has no per-job times.")

    print("\nStock and reorder context")
    print("- Current stock reported   : approximately 250–300 sheets (operator estimate).")
    print("- Supplier arrangement     : operator collects paper; delivery lead time was not established.")
    print("- Daily demand forecast    : not calculated from this one-hour evening sample.")
    print("- Reorder recommendation   : not calculated; a measured pickup time, buffer policy, and")
    print("                              observations across normal operating periods are still needed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
