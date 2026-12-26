# Background Research — Paper Stock Tracking

## Problem being addressed

A small photocopy and printing counter handles many low-value jobs. Counting the physical sheets used can be more useful for paper-stock planning than counting only customer jobs or printed sides. Duplex work needs to be converted to physical sheets, and non-A4 work such as PVC cards should not be included in A4 consumption.

The field sample for this project is a handwritten one-hour log from Sri Lakshmi Xerox. It supports a count of paper used in that sample. It does not establish average daily demand, supplier pickup time, or a reorder threshold.

## Alternatives considered

**Manual stock check and notebook.** This is inexpensive and familiar. It can be adequate when the operator has time to keep the record current, but a busy counter may not consistently record every job or distinguish single-sided from double-sided work.

**General billing and inventory software.** Products such as Vyapar offer broader billing and inventory workflows. Those features may be useful to a shop that already maintains invoices and product stock in the software. This project has a narrower scope: a simple count of A4 sheets from observed job rows. It does not attempt to establish that a general inventory product is unsuitable for every Xerox shop.

## References consulted

1. **Vyapar — Retail inventory management software**  
   https://vyaparapp.in/free/inventory-management-software/retail  
   Used as an example of a general retail inventory product and its feature set. Product features and prices can change; current pricing is not used in this project’s calculations.

2. **Shopify — Safety stock vs. reorder point**  
   https://www.shopify.com/in/blog/safety-stock-vs-reorder-point  
   Background reading on the distinction between a reorder point and safety stock. The standard concepts are relevant, but this project does not apply a numerical reorder formula because the fieldwork did not measure daily demand or the time required for the operator's supplier pickup.

## Scope decision

The implemented program reports the observed job count, recorded charges, and physical A4 sheet count. It deliberately leaves daily forecasting and reorder timing out until the required operating data has been collected.
