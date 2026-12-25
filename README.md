# A4 Paper Ream Reorder & Peak-Hour Estimator

- **Place:** Sri Lakshmi Xerox, D:no 2-25 264, Kundula Rd, Brindavan Gardens, Guntur, Andhra Pradesh 522006
- **Person:** Sri Lakshmi, Owner / Operator
- **Date:** Dec 24, 2026 (fieldwork: 6:27 PM – 6:55 PM IST)
- **Demo Video (3 min):** [FILL IN — Drive / Loom / unlisted YouTube link]

## How to Run
```bash
python3 main.py
```

## Real Output (from `data.csv`)
```text
[PASTE YOUR ACTUAL TERMINAL OUTPUT HERE AFTER ADDING 20+ REAL ROWS TO data.csv]
```

## What This Tool Gets Wrong / Should Not Be Trusted For
- Assumes the 28-minute evening window scales linearly across the whole day (quiet mornings vs. exam-season rushes will skew it).
- Does not account for paper jams, misprints, spiral-binding covers, or A3/bond/legal-size sheets.
- Ignores festival/exam-day demand spikes and supplier delays outside the configured lead time.
