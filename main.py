"""
A4 Paper Ream Reorder & Peak-Hour Estimator
Reads real observed print/copy jobs from data.csv and prints:
1. Total physical A4 sheets used (double-sided jobs use ceil(pages / 2) sheets).
2. Estimated burn rate & reorder warning based on editable stock/lead-time settings.
3. Busiest 30-minute window to pre-stack paper ready.

Handles bad/missing CSV rows cleanly without crashing.
"""

import csv
import math
from collections import defaultdict
from pathlib import Path

# ---- EDITABLE THRESHOLDS (easy to change live during review call) ----
DATA_FILE = Path("data.csv")
SHEETS_PER_REAM = 500
CURRENT_REAMS_IN_STOCK = 4.0       # Update with shop's real stock count
REORDER_LEAD_DAYS = 1.5            # Days it takes supplier to deliver new reams
SAFETY_BUFFER_REAMS = 1.0          # Extra cushion for sudden rush days
ESTIMATED_OPEN_HOURS_PER_DAY = 10  # Adjust to the shop's real daily hours
# ----------------------------------------------------------------------


def parse_time_to_half_hour_bucket(time_str: str) -> str | None:
    parts = time_str.strip().split(":")
    if len(parts) != 2:
        return None
    try:
        hour = int(parts[0])
        minute = int(parts[1])
    except ValueError:
        return None
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None
    bucket_min = 0 if minute < 30 else 30
    end_hour = hour if bucket_min == 0 else (hour + 1) % 24
    end_min = 30 if bucket_min == 0 else 0
    return f"{hour:02d}:{bucket_min:02d}–{end_hour:02d}:{end_min:02d}"


def physical_sheets_for_job(pages_per_copy: int, copies: int, sided: str) -> int:
    s = sided.strip().lower()
    if s in {"double", "duplex", "2", "both", "double-sided"}:
        sheets_per_copy = math.ceil(pages_per_copy / 2)
    else:
        sheets_per_copy = pages_per_copy
    return sheets_per_copy * copies


def parse_minutes(time_str: str) -> int | None:
    parts = time_str.strip().split(":")
    if len(parts) != 2:
        return None
    try:
        h, m = int(parts[0]), int(parts[1])
    except ValueError:
        return None
    if not (0 <= h <= 23 and 0 <= m <= 59):
        return None
    return h * 60 + m


def main() -> None:
    if not DATA_FILE.exists():
        print(f"Error: {DATA_FILE} not found.")
        return

    valid_rows = 0
    skipped_rows = []
    total_sheets = 0
    total_revenue = 0.0
    timestamps = []
    bucket_sheets = defaultdict(int)
    bucket_jobs = defaultdict(int)

    with DATA_FILE.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):
            try:
                time_raw = (row.get("time") or "").strip()
                pages_raw = (row.get("pages_per_copy") or "").strip()
                copies_raw = (row.get("copies") or "").strip()
                sided_raw = (row.get("sided") or "single").strip()
                price_raw = (row.get("price_rs") or "0").strip()

                mins = parse_minutes(time_raw)
                bucket = parse_time_to_half_hour_bucket(time_raw)
                if mins is None or bucket is None:
                    raise ValueError(f"invalid time '{time_raw}'")

                pages = int(pages_raw)
                copies = int(copies_raw)
                if pages <= 0 or copies <= 0:
                    raise ValueError("pages/copies must be positive integers")

                price = float(price_raw) if price_raw else 0.0
                if price < 0:
                    raise ValueError("negative price")

                sheets = physical_sheets_for_job(pages, copies, sided_raw)
            except Exception as exc:
                skipped_rows.append((line_num, str(exc)))
                continue

            valid_rows += 1
            total_sheets += sheets
            total_revenue += price
            timestamps.append(mins)
            bucket_sheets[bucket] += sheets
            bucket_jobs[bucket] += 1

    print("=== A4 Paper Ream Reorder & Peak-Hour Estimator ===")
    if valid_rows == 0:
        print("No valid job rows found yet. Add real observed jobs to data.csv first.")
        if skipped_rows:
            print(f"Skipped {len(skipped_rows)} invalid row(s): {skipped_rows}")
        return

    observed_span_hours = max((max(timestamps) - min(timestamps)) / 60.0, 0.25)
    sheets_per_hour = total_sheets / observed_span_hours
    est_daily_sheets = sheets_per_hour * ESTIMATED_OPEN_HOURS_PER_DAY
    est_daily_reams = est_daily_sheets / SHEETS_PER_REAM

    reorder_trigger_reams = (est_daily_reams * REORDER_LEAD_DAYS) + SAFETY_BUFFER_REAMS
    days_until_empty = (
        CURRENT_REAMS_IN_STOCK / est_daily_reams if est_daily_reams > 0 else float("inf")
    )

    peak_bucket = max(bucket_sheets, key=bucket_sheets.get)

    print(f"Valid jobs analyzed : {valid_rows}")
    print(f"Skipped bad rows    : {len(skipped_rows)}")
    for ln, reason in skipped_rows:
        print(f"  - Line {ln}: {reason}")
    print(f"Observed span       : {observed_span_hours:.2f} hrs")
    print(f"Physical A4 sheets  : {total_sheets} sheets ({total_sheets / SHEETS_PER_REAM:.2f} reams)")
    print(f"Recorded revenue    : Rs {total_revenue:.2f}")
    print(f"Est. daily burn     : {est_daily_sheets:.0f} sheets/day (~{est_daily_reams:.2f} reams/day)")
    print(f"Current stock       : {CURRENT_REAMS_IN_STOCK:.2f} reams (~{days_until_empty:.1f} days left)")
    print(f"Reorder trigger     : {reorder_trigger_reams:.2f} reams (lead {REORDER_LEAD_DAYS}d + buffer {SAFETY_BUFFER_REAMS} ream)")
    if CURRENT_REAMS_IN_STOCK <= reorder_trigger_reams:
        print("RECOMMENDATION      : REORDER NOW — stock is at or below the reorder trigger.")
    else:
        days_to_order = (CURRENT_REAMS_IN_STOCK - reorder_trigger_reams) / est_daily_reams
        print(f"RECOMMENDATION      : OK for now — reorder in ~{days_to_order:.1f} day(s).")
    print(
        f"Busiest 30-min slot : {peak_bucket} "
        f"({bucket_sheets[peak_bucket]} sheets across {bucket_jobs[peak_bucket]} jobs) — pre-stack paper before this window."
    )


if __name__ == "__main__":
    main()
