# Data source and assumptions

**Generated data.** The notebook creates 3,600 fictional online orders for 500 synthetic customer IDs using NumPy's default random generator and seed 2025. No real customer records or external data downloads are involved.

- The calendar spans 1 January to 31 December 2025. Each day is sampled with a weight based on its month. October, November and December have higher weights, so the peak partly reflects the simulation design.
- Each buyer places at least one order. Lognormal sampling weights allocate the other 3,100 orders, allowing customers to differ in purchase frequency. Dates are assigned independently, so these data cannot measure churn reliably.
- Each order has one category. The probabilities for Electronics, Fashion, Home and Books are 22%, 36%, 25% and 17%. Amounts follow lognormal distributions with respective medians of INR 3,200, 1,350, 1,900 and 620 before rounding to whole rupees. The log-scale standard deviation is 0.52.
- Revenue equals the sum of order amounts. The model omits returns, costs, tax and shipping. The calculations measure gross sales, not profit.
- A customer's rank uses annual spend, with ascending customer ID as a tie-breaker. The first 50 buyers are the top decile. The first 100 include that decile and the next 50 buyers.
- The analysis tests the 80/20 rule. It also finds the smallest group of highest spenders whose cumulative share reaches at least 80%.
- The recommendations are proposed tests. Validate the sample patterns using authorized business data before taking action.
