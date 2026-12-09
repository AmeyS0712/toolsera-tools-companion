# SQL sample: expected interpretation

Input: [`developer-sql-query.sql`](../sample-inputs/developer-sql-query.sql)

The query groups completed demo orders by `customer_id`, considers records on or after 1 January 2026, keeps groups whose summed `total_amount` exceeds 1,000, and sorts by lifetime value from highest to lowest.

No concrete result set is supplied because this repository does not include a matching database or seed rows. The result depends on the contents of `demo_orders` and the SQL dialect. Create a test table and insert fictional rows before running the query.
