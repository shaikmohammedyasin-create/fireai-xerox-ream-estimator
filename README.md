# A4 Paper Usage Summary — Sri Lakshmi Xerox

This small Python program summarises the 20 jobs recorded during a one-hour field observation at Sri Lakshmi Xerox, Brindavan Gardens, Guntur, on 24 December 2026. The source is the handwritten sheet in `photos/handwritten_log_1830_1930.jpg`.

It counts physical A4 sheets rather than printed sides. A single-sided page uses one sheet; a double-sided job uses the ceiling of pages divided by two. PVC-card and other non-A4 jobs are retained in the job and charge totals but do not add to A4 sheet use.

## Run

Python 3.10 or later is recommended. The program uses only the Python standard library.

```bash
python3 main.py
```

To analyse a different CSV:

```bash
python3 main.py --data path/to/data.csv
```

## Result for the supplied field sample

With the supplied `data.csv`, the program reports:

- 20 valid jobs and no skipped rows.
- 63 physical A4 sheets, or 0.126 reams at 500 sheets per ream.
- Rs 466.00 in recorded job charges. This includes the Rs 70 charge recorded for the assignment/record job, which also mentions binding; it should not be read as pure photocopy revenue.
- 250–300 sheets as the operator's approximate stock estimate.
- No busiest 30-minute result, because the handwritten sheet records a window but not a time for each individual job.

## Limits of this result

The 63-sheet count describes the recorded sample only. The log covers 6:30 PM–7:30 PM, within the operator's reported evening rush. It is not a representative full-day sample, so the program deliberately does not multiply this rate across the shop's six operating hours or present it as daily consumption.

The operator said paper is collected from the supplier rather than delivered. The time needed for that trip was not measured. A safety-stock policy was also not established. For those reasons, the program does not produce a reorder date or tell the operator to reorder now.

The `time` and `wait_min` fields remain blank because those values were not written down for individual jobs. They have not been estimated or backfilled.

## Files

- `main.py` — calculation and CSV validation.
- `data.csv` — transcription of the 20 recorded jobs.
- `fieldwork.md` — visit notes and data-collection method.
- `reflection.md` — project reflection.
- `research.md` — brief notes on alternative approaches and background reading.
- `photos/` — field photographs and the handwritten transaction sheet.
- `Sri_Lakshmi_Xerox_Real_Fieldwork.xlsx` — workbook containing the transaction transcription and shop profile.

## Demo recording

- [3-minute screen recording](https://drive.google.com/file/d/1BOV3TEzD0CVYhNiB7M9jdwQw7wQLDQMG/view?usp=drivesdk)
