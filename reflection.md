# Reflection

My first version of the tool was based on assumptions that I had not checked at the shop. I treated restocking as if a supplier delivered paper and used a longer working day in the calculation. The conversation with Sri Lakshmi changed that picture: she collects paper herself, and the shop operates in two shifts, from 9:00 AM to noon and from 6:00 PM to 9:00 PM. I had to revise the way I described the stock and restocking problem.

Working through the handwritten job sheet also made me pay closer attention to the difference between printed pages and physical sheets. A double-sided job uses fewer sheets than the number of printed sides, while PVC-card work does not use A4 paper. I kept the recorded job charges separate from paper consumption. One entry includes a binding charge, and the handwritten record does not split that amount into separate services.

The sample contains 20 jobs from the evening observation window. It does not contain a timestamp or waiting time for each customer. I initially wanted the program to estimate the busiest half-hour and daily paper demand, but the source data cannot support either result. Multiplying one busy evening hour across all six operating hours would give a misleading daily figure. I removed that forecast rather than present it as a reliable estimate.

AI tools helped me structure the Python script, check the sheet-count calculation, and review how invalid rows should be handled. They did not replace the fieldwork. I still had to compare the transcription with the handwritten sheet and ask the operator about unclear entries. I learned that a plausible generated answer is not evidence, and that a calculation is only as useful as the data and assumptions behind it.

If I continue this project, I would record individual job times, collect observations during both shifts over several days, count the paper stock rather than estimate it, and measure how long a supplier pickup takes. Those details would make it possible to test a daily-use estimate and set a reorder rule based on the shop's actual routine. For now, the project is a summary of one observed hour, not a complete inventory forecasting system.
