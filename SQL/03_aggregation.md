# Topic 6: Aggregation (COUNT, SUM, AVG, MAX, MIN)

So far, each query has worked row by row. **Aggregation** combines many rows into one value: "number of orders," "total revenue," or "average price."

## Aggregate functions

| Function | What it does |
|---|---|
| `COUNT(*)` | Counts rows (including those with NULL values) |
| `COUNT(col)` | Counts the column's **non-NULL** values |
| `COUNT(DISTINCT col)` | Counts unique non-NULL values |
| `SUM(col)` | Sum |
| `AVG(col)` | Average |
| `MIN(col)`, `MAX(col)` | Minimum / maximum |

```sql
SELECT COUNT(*) AS total_customers,
       COUNT(phone) AS with_phone,
       COUNT(DISTINCT state) AS states
FROM customers;
```

**Output:**

| total_customers | with_phone | states |
|---|---|---|
| 1445 | 178 | 3 |

Remember the difference between `COUNT(*)` and `COUNT(phone)`: NULL values in `phone` are not counted by `COUNT(phone)`. This is rule 3 for NULL (file 02): aggregate functions ignore NULL. The same applies to `AVG`, `SUM`, `MIN`, and `MAX`.

```sql
SELECT MIN(list_price) AS cheapest,
       MAX(list_price) AS costliest,
       ROUND(AVG(list_price), 2) AS avg_price
FROM products;
```

**Output:**

| cheapest | costliest | avg_price |
|---|---|---|
| 89.99 | 11999.99 | 1520.59 |

### Net revenue

In file 01, we calculated `line_total`. Putting it inside `SUM` gives the total revenue. In this tutorial, **net revenue** means this:

```sql
SELECT SUM(quantity) AS units_sold,
       ROUND(SUM(quantity * list_price * (1 - discount)), 2) AS net_revenue
FROM order_items;
```

**Output:**

| units_sold | net_revenue |
|---|---|
| 7078 | 7689116.56 |

This includes all orders, including Rejected and Pending ones. To filter by status, first join with `orders` (file 04).

---
