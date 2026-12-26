# Fieldwork Notes — Sri Lakshmi Xerox

## Visit details

- **Business:** Sri Lakshmi Xerox
- **Location recorded:** D:no:2-25 264, Kundula Rd, Brindavan Gardens, Guntur, Andhra Pradesh 522006
- **Person spoken to:** Sri Lakshmi, operator
- **Visit date:** 24 December 2026
- **Visit photographs:** `photo1_shop_rush_1827.jpg` (18:27 IST) and `photo2_canon_machine_1855.jpg` (18:55 IST)
- **Transaction sheet:** `handwritten_log_1830_1930.jpg`, headed 6:30 PM–7:30 PM; 20 numbered jobs

## Information shared by the operator

- **A4 stock:** approximately 250–300 sheets, or about 0.5–0.6 of a 500-sheet ream. This was an estimate; the stack was not counted during the visit.
- **Restocking:** the operator goes to the supplier and brings paper back. The supplier does not deliver. The duration of the trip was not measured.
- **Opening hours:** 9:00 AM–12:00 PM and 6:00 PM–9:00 PM, six hours in total.
- **Busy period:** the operator identified 6:00 PM–9:00 PM as the busiest period, particularly after colleges and schools close. B&W photocopies and binding work were mentioned.

## Transaction recording

I recorded 20 consecutive jobs on the handwritten sheet during the stated one-hour window and transcribed them into `data.csv`. The original wording is retained in the workbook's `handwritten_raw` column.

The operator clarified three entries that were not clear enough from the first reading:

- `SLX017`: five colour pages, Rs 50.
- `SLX019`: seven photocopy pages with records/assignment binding, Rs 70 total.
- `SLX020`: two B&W photocopy pages, Rs 2.

The Rs 70 for `SLX019` is the total recorded job charge; the source does not separate the photocopy and binding components.

## Data limitations

The sheet gives a time range for the observation, not an individual timestamp for each job. It also does not record waiting time. The `time` and `wait_min` cells are therefore blank in the CSV and workbook.

The stock quantity is approximate, the supplier pickup duration is unknown, and the sample covers only one evening hour. It cannot establish average daily paper use or a dependable reorder point. The current program reports the observed sheet count and makes those limits explicit instead of filling the gaps with assumptions.
