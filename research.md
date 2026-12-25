# Research — A4 Paper Ream Reorder & Peak-Hour Estimator

**Target person:** Local Xerox shop operator/owner at D:no 2-25 264, Kundula Rd, Brindavan Gardens, Guntur, Andhra Pradesh 522006 (name to be updated from `fieldwork.md`).

## The Problem (5 lines)
1. Walk-in Xerox and print shops near homes and colleges handle dozens of tiny cash/UPI jobs every hour (1-page ID copies, 5–20 page notes, double-sided handouts).
2. Because jobs are paid instantly via PhonePe QR or cash with no invoices generated, there is no live count of physical A4 sheets consumed during the day.
3. Paper reams (500 sheets/ream) get reordered by memory or visual shelf checks, risking run-outs during sudden rush windows or overbuying stock that ties up cash and shelf space.
4. Double-sided jobs consume half as many physical sheets as total printed pages, making quick mental estimates misleading during busy queues.
5. A tiny tool running on real logged job rows can tell the operator one actionable thing: when to reorder A4 reams before stock runs dry, and which 30-minute window needs pre-stacked paper ready.

## 2 Existing Solutions & Why They Don't Fit

1. **Paper notebook / eyeballing the shelf stack (or relying only on the copier's raw page counter)**
   - Costs ₹0 and takes zero learning, which is why most neighborhood shops use it.
   - Fails during rush hours: nobody has time to tally double-sided vs. single-sided sheet counts by hand, and a raw copier counter doesn't forecast *when* to reorder based on supplier lead time or highlight peak 30-minute rush slots.

2. **Generic retail billing/inventory apps (e.g., Vyapar)**
   - Built around GST invoices, barcodes, customer ("party") entries, and per-SKU checkout flows, with paid desktop plans starting around ₹3,799/year (mobile Silver from ₹699/year).
   - Overkill for a micro-transaction Xerox counter: creating an invoice for a ₹2 single-sided photocopy slows down the queue far more than the margin justifies.

## 2 Sources Actually Read

1. **Vyapar App — Retail Store Inventory Management Software**
   - URL: https://vyaparapp.in/free/inventory-management-software/retail
   - Note: Vyapar focuses on barcode scanning, automatic stock deduction tied to generated invoices, supplier purchase orders, and GST billing workflows. While strong for packaged retail SKUs, tying stock updates to individual invoices adds too much friction for fast ₹2–₹20 cash/UPI print jobs. Paid tiers start at ₹699/year (mobile Silver) and ₹3,799/year (desktop Silver), which is unnecessary overhead for tracking a single core consumable (A4 paper).

2. **Shopify — Safety Stock vs Reorder Point: Differences & Formulas** (Updated Dec 4, 2026)
   - URL: https://www.shopify.com/in/blog/safety-stock-vs-reorder-point
   - Note: Defines the standard reorder point logic using daily consumption velocity, supplier delivery lead time, and a safety buffer (`safety stock = (max daily sales × max lead time) − (avg daily sales × avg lead time)`). It highlights why relying on fixed eyeballed numbers fails when demand spikes unexpectedly. For our tool, translating raw print jobs into physical A4 sheets lets us apply a simplified lead-time reorder warning tailored to one shop's real pace.
