**Created:** 12/26/2026 10:26:57  
**Updated:** 12/26/2026 10:31:24  
**Exported:** 12/26/2026 11:02:28  
**Link:** [https://chatgpt.com/c/6b2f4918-c948-83ec-b7b8-944b0a10ee3f](https://chatgpt.com/c/6b2f4918-c948-83ec-b7b8-944b0a10ee3f)  

## Response:
12/26/2026, 10:28:03 AM

> **Searched files for relevant information**
>
> 
>
> Worked for 41s

# Amazon Brazil - End-to-End SQL Data Analysis Project

## 1\. How to transform your project into a professional portfolio project

Your current project is a good starting point because it contains **14 business-driven SQL questions** rather than random SQL exercises. Each question connects a technical requirement with a stakeholder's business objective.

However, I would upgrade it from a **SQL Question-Answer Project** into an **End-to-End E-commerce Business Analysis Case Study using MySQL**\.

The difference is important\:

| Basic SQL Project | Professional SQL Analysis Project |
|--------|--------|
| Business questions | Business problems and objectives |
| SQL queries | Reusable, organized SQL analysis |
| Query outputs | Validated business metrics |
| Tables and columns | Data model and relationships |
| Top 5 categories | Performance drivers and recommendations |
| Screenshots of queries | Executive insights and evidence |
| SQL practice | End-to-end analytical workflow |

### Recommended project title

# Amazon Brazil - E-commerce Performance &amp; Operations Analysis

**Project type\:** End-to-End SQL Data Analytics Project
**Domain\:** E-commerce, Retail &amp; Supply Chain
**Database\:** MySQL 8.0+
**Primary tool\:** SQL
**Supporting tools\:** MySQL Workbench, GitHub, Excel/Power BI for optional visualization
**Difficulty\:** Intermediate to Advanced

> **Important\:** Present this as an Amazon Brazil-themed analytical case study unless the dataset's actual ownership and source establish that it is Amazon's internal database. Do not claim that you worked with Amazon's confidential data without evidence.

I have reviewed the 14 questions you provided. I have not yet verified the contents of `amazon.sql` or `amazon_data_dictionary.txt`, so the following architecture is based on your stated requirements. Actual table names, relationships and metrics should be confirmed against those files before implementation.

---

## 2\. What should be displayed in your project?

Your project should demonstrate six analytical capabilities\:

**01\. Data understanding**

Dataset source, tables, columns, primary keys, foreign keys, relationships and data quality.

---

**02\. Business performance**

Revenue, orders, average order value, growth, product and category performance.

---

**03\. Customer intelligence**

Customer spending, purchase frequency, geographical distribution and engagement.

---

**04\. Seller and operational intelligence**

Active sellers, inactive sellers, fulfilled orders, seller performance and delivery efficiency.

---

**05\. SQL engineering**

Joins, CTEs, subqueries, window functions, aggregation, views, validation and query optimization.

---

**06\. Business storytelling**

Findings, supporting evidence, recommendations, limitations and an executive summary.

The final reviewer should understand not only **whether you can write SQL**, but also **whether you can use SQL to solve a business problem**\.

---

# 3\. Project workflow and analytical architecture

This is the architecture I recommend for your project.

Recommended analytical pipeline - from raw transactional data to decision-ready insights.

## 4\. Project folder structure

I recommend keeping the repository organized by **analytical responsibility**, rather than placing 14 unrelated `.sql` files in the root folder.

```text
amazon-brazil-sql-analysis/
│
├── README.md
├── LICENSE
├── .gitignore
│
├── data/
│   ├── raw/
│   │   ├── amazon.sql
│   │   └── amazon_data_dictionary.txt
│   │
│   └── README.md
│
├── database/
│   ├── 01_create_database.sql
│   ├── 02_import_instructions.md
│   ├── 03_constraints_and_indexes.sql
│   └── 04_verify_database.sql
│
├── sql/
│   ├── 01_data_exploration/
│   │   ├── 01_table_overview.sql
│   │   ├── 02_row_counts.sql
│   │   ├── 03_date_range.sql
│   │   └── 04_column_profiling.sql
│   │
│   ├── 02_data_quality/
│   │   ├── 01_null_analysis.sql
│   │   ├── 02_duplicate_checks.sql
│   │   ├── 03_referential_integrity.sql
│   │   └── 04_business_rule_checks.sql
│   │
│   ├── 03_sales_analysis/
│   │   ├── q02_category_running_revenue.sql
│   │   ├── q08_top_categories.sql
│   │   └── q14_peak_order_month.sql
│   │
│   ├── 04_customer_analysis/
│   │   ├── q04_top_spending_customer.sql
│   │   ├── q06_orders_by_customer_state.sql
│   │   └── q13_customers_without_reviews.sql
│   │
│   ├── 05_seller_analysis/
│   │   ├── q01_orders_by_seller_state.sql
│   │   ├── q07_sellers_without_orders.sql
│   │   └── q11_above_average_sellers.sql
│   │
│   ├── 06_product_analysis/
│   │   ├── q05_category_review_scores.sql
│   │   └── q10_products_never_ordered.sql
│   │
│   ├── 07_payment_analysis/
│   │   └── q03_payment_method_analysis.sql
│   │
│   ├── 08_logistics_analysis/
│   │   ├── q09_median_delivery_time.sql
│   │   └── q12_review_scores_by_state.sql
│   │
│   ├── 09_advanced_analysis/
│   │   ├── monthly_growth.sql
│   │   ├── repeat_customer_analysis.sql
│   │   ├── late_delivery_analysis.sql
│   │   └── seller_revenue_concentration.sql
│   │
│   ├── 10_views/
│   │   └── analytical_views.sql
│   │
│   └── 11_optimization/
│       ├── index_analysis.sql
│       └── explain_queries.sql
│
├── results/
│   ├── csv/
│   └── screenshots/
│
├── docs/
│   ├── business_problem.md
│   ├── data_dictionary.md
│   ├── data_model.md
│   ├── erd.png
│   ├── kpi_definitions.md
│   ├── data_quality_report.md
│   ├── business_insights.md
│   └── limitations.md
│
├── reports/
│   ├── executive_summary.pdf
│   └── presentation.pdf
│
└── submission/
    └── submission_checklist.md
```

### Why this structure is better

- **Easy to review\:** A recruiter can locate the required analysis immediately.
- **Reproducible\:** Another analyst can import the database and execute the scripts.
- **Maintainable\:** Data-quality queries are separated from business analysis.
- **Scalable\:** New questions can be added without disturbing existing files.
- **Professional\:** Documentation, implementation and results are clearly separated.

**Dataset decision\:** If `amazon.sql` is very large, do not commit it directly to GitHub. Instead, document its original source, version, download instructions and any applicable license. If redistribution is permitted and the file is manageable, including it is convenient.

---

# 5\. What to display in the README.md

The README is the **front page of your entire project**\. A recruiter should understand the project's value without opening every SQL file.

I recommend the following structure.

## 5.1 Project overview

### Business problem

The e-commerce platform requires a comprehensive analysis of transactional data to evaluate\:

- Sales and revenue performance.
- Customer purchasing behavior.
- Seller productivity and participation.
- Product and category performance.
- Payment preferences.
- Delivery efficiency.
- Customer satisfaction.
- Regional business opportunities.

The objective is to transform relational transactional data into actionable insights that support commercial, operational and strategic decisions.

## 5.2 Business objectives

| Department | Analytical objective |
|--------|--------|
| Executive Management | Revenue and overall performance |
| Marketing | Customer behavior and regional demand |
| CRM | High-value and repeat customers |
| Merchandising | Product and category performance |
| Seller Management | Active and inactive sellers |
| Finance | Payment behavior and order value |
| Supply Chain | Delivery efficiency |
| Customer Experience | Review scores and satisfaction |

## 5.3 Dataset overview

Display the actual statistics after importing the database.

| Metric | Actual value |
|--------|--------|
| Total tables | To be calculated |
| Total customers | To be calculated |
| Total sellers | To be calculated |
| Total products | To be calculated |
| Total orders | To be calculated |
| Total order items | To be calculated |
| Total payments | To be calculated |
| Total reviews | To be calculated |
| Start date | To be calculated |
| End date | To be calculated |
| Total states covered | To be calculated |

Do not manually assume dataset statistics. Generate them using SQL and document the results.

## 5.4 Entity Relationship Diagram - ERD

An ERD should be one of the first visuals in your project.

Below is an **illustrative relational model**, not the verified schema of your files.

Illustrative one-to-many relationships. Replace this with the actual ERD after inspecting the data dictionary.

The final ERD should include\:

- Actual table names.
- Primary keys.
- Foreign keys.
- Relationship cardinality.
- Relevant columns and data types.
- Bridge tables, if present.
- Nullable relationships, where applicable.

You can create the ERD using **MySQL Workbench → Database → Reverse Engineer**, if the imported database structure supports it.

---

# 6\. Define business KPIs before writing analysis queries

One major improvement would be creating a dedicated `kpi_definitions.md`\.

This prevents different queries from calculating the same business metric differently.

| KPI | Definition |
|--------|--------|
| Total Orders | Count of distinct order IDs |
| Total Customers | Count of distinct customers |
| Active Sellers | Sellers meeting the defined activity criteria |
| Product Revenue | Sum of eligible product line values |
| Gross Order Value | Defined eligible order transaction value |
| Average Order Value | Eligible order value divided by distinct eligible orders |
| Average Review Score | Mean review score at the chosen analytical grain |
| Repeat Customer Rate | Customers with more than one eligible order / eligible customers |
| Cancellation Rate | Cancelled orders / total orders |
| Late Delivery Rate | Late delivered orders / delivered orders with valid dates |
| Median Delivery Time | Middle observed delivery duration |
| Revenue Contribution % | Segment revenue / total eligible revenue × 100 |

### Example KPI definition

**Average Order Value - AOV**

$$
AOV=\frac{\text{Eligible Order Value}}{\text{Distinct Eligible Orders}}
$$

But you must specify\:

- Whether cancelled orders are excluded.
- Whether shipping charges are included.
- Whether discounts are deducted.
- Whether payment installments are included only once in the total.
- Which date is used.
- What happens when there are multiple items or payment records per order.

This is where a professional analysis differs from simply applying `SUM()` and `COUNT()`\.

---

# 7\. Improve your existing 14 business questions

Your existing questions should remain the **core mandatory project**\. I would improve their analytical definitions and expected outputs.

## 7.1 Question-wise improvement plan

| Q | Analysis | SQL skills | Improvement |
|--------|--------|--------|--------|
| Q1 | Orders by seller state | JOIN, GROUP BY, COUNT DISTINCT | Include share of total fulfilled orders |
| Q2 | Cumulative category revenue | CTE, SUM OVER | Define time grain and revenue eligibility |
| Q3 | Payment method and AOV | Aggregation, JOIN, NULLIF | Separate payment share from order-level AOV |
| Q4 | Highest-spending customer | GROUP BY, ORDER BY | Define customer identity and eligible spend |
| Q5 | Category review score | Multi-table JOIN, AVG | Include review count |
| Q6 | Orders by customer and state | GROUP BY, JOIN | Include distinct order count |
| Q7 | Sellers without fulfilled orders | NOT EXISTS, LEFT JOIN | Separate never-ordered and never-fulfilled sellers |
| Q8 | Top 5 categories | JOIN, GROUP BY, LIMIT | Include revenue contribution |
| Q9 | Median delivery time | CTE, ROW\_NUMBER, COUNT | Use actual delivered orders and valid dates |
| Q10 | Never-ordered products | NOT EXISTS | Include category and seller where valid |
| Q11 | Above-average sellers | CTE, subquery | Include zero-order sellers in baseline if appropriate |
| Q12 | Review scores by state | JOIN, AVG | Include sample size and destination definition |
| Q13 | Customers without reviews | NOT EXISTS | Use consistent customer identity |
| Q14 | Peak order month | DATE\_FORMAT, GROUP BY | Distinguish calendar month from year-month |

## 7.2 Add expected output columns

Each question should specify what the output must contain, without revealing the SQL solution.

For example\:

### Q1. Seller-side regional fulfillment

**Business objective\:** Identify states with the highest fulfilled order volume.

**Expected output\:**

| Column | Description |
|--------|--------|
| seller\_state | Seller location |
| total\_fulfilled\_orders | Distinct fulfilled order count |
| order\_share\_pct | Percentage contribution to total |
| state\_rank | Ranking by order volume |

**Expected ordering\:** Highest fulfilled order count first.

**Acceptance criteria\:**

- Only eligible fulfilled orders are included.
- Multiple items from the same order and state do not duplicate the order count.
- Total state-level counts are reconciled with the defined overall metric, accounting for orders spanning multiple states if applicable.

This format gives students enough direction to understand the deliverable without giving them the query.

---

# 8\. Add advanced business questions

Your 14 questions cover several fundamentals, but they do not yet cover the full range of a strong e-commerce SQL project.

I would expand the project to **25 core questions**, with optional bonus challenges.

## Module A - Sales and revenue analysis

| ID | Business question | Primary SQL concept |
|--------|--------|--------|
| Q15 | Calculate monthly revenue and month-over-month growth | LAG, CTE |
| Q16 | Calculate each category's contribution to overall revenue | SUM OVER, percentage |
| Q17 | Identify the top 10 products by revenue within each category | DENSE\_RANK |
| Q18 | Calculate rolling 3-month revenue | Window frames |

## Module B - Customer intelligence

| ID | Business question | Primary SQL concept |
|--------|--------|--------|
| Q19 | Calculate the percentage of repeat customers | CTE, conditional aggregation |
| Q20 | Segment customers into spending tiers | CASE, CTE |
| Q21 | Calculate monthly new versus returning customers | Subqueries, date functions |
| Q22 | Identify customers whose spending exceeds the average customer | HAVING, subquery |

## Module C - Seller performance

| ID | Business question | Primary SQL concept |
|--------|--------|--------|
| Q23 | Rank sellers by revenue within their respective states | RANK, PARTITION BY |
| Q24 | Calculate seller revenue concentration and cumulative contribution | Window functions |
| Q25 | Identify sellers with high order volume but low average ratings | CTE, HAVING |

### Optional advanced challenges

Only add these if the relevant data exists.

| Business challenge | SQL skills |
|--------|--------|
| Late delivery rate by state | CASE, conditional aggregation |
| Delivery delay versus review score | CTE, CASE, AVG |
| Product cancellation patterns | Multi-table JOIN |
| Average delivery time by category | Date functions |
| Best and worst month for each category | Window functions |
| Top 3 payment methods per state | DENSE\_RANK |
| Category revenue ranking changes over time | LAG, RANK |
| Customers with orders in consecutive months | Window functions, self joins |
| Seller inactivity period | MAX, DATEDIFF |
| Revenue Pareto analysis | Cumulative windows |
| Customer cohort retention | CTE, date calculations |
| Customer RFM segmentation | Aggregation, NTILE |
| Payment transaction reconciliation | GROUP BY, validation |
| Order-to-delivery lifecycle analysis | Timestamp functions |

**Recommended difficulty distribution\:**

Beginner

# 8

32%

Intermediate

# 11

44%

Advanced

# 6

24%

25 mandatory questions Bonus challenges separate

This is a proposed teaching distribution, not a measured assessment of the existing dataset.

---

# 9\. SQL concepts coverage matrix

Since this is also a project for your students, you should explicitly ensure that the questions collectively cover the SQL curriculum.

| SQL concept | Where to apply |
|--------|--------|
| SELECT, WHERE | Initial exploration |
| DISTINCT | Unique customers, sellers, states |
| ORDER BY, LIMIT | Top-performing entities |
| AND, OR, NOT, IN | Order status filtering |
| BETWEEN | Date range analysis |
| LIKE, REGEXP | Data-quality checks, if suitable |
| IS NULL, COALESCE | Missing-value handling |
| Numeric functions | Revenue and percentages |
| String functions | Standardization and labels |
| Date functions | Delivery and monthly analysis |
| CASE WHEN | Customer and seller segmentation |
| GROUP BY | Aggregated performance |
| HAVING | Above-average entities |
| INNER JOIN | Transactional analysis |
| LEFT JOIN | Inactive sellers and products |
| RIGHT JOIN | Optional equivalent join exercise |
| SELF JOIN | Sequential or comparative analysis |
| UNION, UNION ALL | Comparative datasets, if justified |
| INTERSECT equivalent | Common entities |
| EXCEPT equivalent | Anti-join analysis |
| Subquery in WHERE | Above-average performance |
| Subquery in SELECT | Comparative metrics |
| Subquery in FROM | Derived analytical tables |
| Correlated subquery | Entity-level comparisons |
| EXISTS, NOT EXISTS | Inactive entities |
| CTE | Multi-step business analysis |
| Recursive CTE | Optional calendar generation |
| ROW\_NUMBER | Median and ordering |
| RANK, DENSE\_RANK | Performance rankings |
| LAG, LEAD | Period comparisons |
| FIRST\_VALUE, LAST\_VALUE | Time-series analysis |
| NTILE | Segmentation |
| SUM OVER | Running revenue |
| AVG OVER | Moving averages |
| Window frames | Rolling metrics |
| Views | Reusable analytical models |
| Indexes | Performance improvement |
| EXPLAIN | Query execution analysis |
| Constraints | Data integrity |
| Transactions | Separate controlled practice |
| Stored procedures | Optional parameterized reporting |

### My recommendation on stored procedures and triggers

Do not force every SQL topic into the main business analysis.

For example\:

- A stored procedure can provide category performance for a given date range.
- A view can standardize eligible sales.
- Index analysis can demonstrate optimization.
- Triggers and transactions should be separate optional database-engineering exercises, not modifications to the original transactional data.

The project should remain primarily a **read-oriented data analysis project**\.

---

# 10\. Add a dedicated Data Quality and Validation phase

This is one of the most important missing sections.

Before answering any business question, investigate whether the data is reliable enough to support the conclusion.

## 10.1 Data-quality checklist

| Check | Purpose |
|--------|--------|
| Table row counts | Confirm successful import |
| Primary-key uniqueness | Detect duplicate entities |
| Missing values | Identify incomplete data |
| Orphan foreign keys | Check relational integrity |
| Duplicate transactions | Prevent inflated metrics |
| Invalid dates | Prevent incorrect delivery calculations |
| Negative or zero prices | Identify suspicious transactions |
| Missing categories | Avoid silent category exclusion |
| Order status distribution | Understand eligible transactions |
| Payment totals | Check payment/order consistency |
| Review distribution | Identify missing or unusual scores |
| Date coverage | Establish analysis period |

## 10.2 Example: Duplicate check

The actual key must be verified from the schema.

```sql
SELECT
    order_id,
    COUNT(*) AS duplicate_count
FROM orders
GROUP BY order_id
HAVING COUNT(*) > 1;
```

## 10.3 Example: Missing delivery dates

```sql
SELECT
    order_status,
    COUNT(*) AS total_orders,
    SUM(delivered_date IS NULL) AS missing_delivery_dates,
    ROUND(
        100.0 * SUM(delivered_date IS NULL)
        / NULLIF(COUNT(*), 0),
        2
    ) AS missing_percentage
FROM orders
GROUP BY order_status;
```

Column names are illustrative until the actual dictionary is inspected.

## 10.4 Example: Referential integrity

```sql
SELECT
    oi.order_id
FROM order_items AS oi
LEFT JOIN orders AS o
    ON oi.order_id = o.order_id
WHERE o.order_id IS NULL;
```

## 10.5 Data-quality report

Create a small table in `data_quality_report.md`\:

| Check | Records affected | Severity | Action |
|--------|--------|--------|--------|
| Duplicate order IDs | Actual result | High | Investigate |
| Missing product category | Actual result | Medium | Document/exclude or group |
| Missing delivery date | Actual result | Context-dependent | Exclude from delivery metric |
| Orphan order items | Actual result | High | Investigate import |
| Missing reviews | Actual result | Expected in many cases | Do not treat as zero rating |

Do not automatically delete records from the original database. First understand whether the missingness is an error or a legitimate business condition.

---

# 11\. Prevent incorrect business metrics caused by joins

This is an essential technical section to include in your project documentation.

## The fan-out problem

Suppose one order contains\:

- 3 order items.
- 2 payment records.
- 1 review record.

Joining all three tables directly may produce\:

$$
3 \times 2 \times 1 = 6 \text{ rows}
$$

If you then sum the payment values, the payment amount can be repeated three times.

```svg
<svg viewBox="0 0 340 205" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="120" y="8" width="100" height="35" rx="6" fill="#2563eb" fill-opacity=".15" stroke="#2563eb" /><text x="170" y="30" font-size="12" text-anchor="middle" fill="currentColor">1 Order</text><path d="M170 43 V64 H70 V81 M170 64 H270 V81" fill="none" stroke="currentColor" stroke-opacity=".6" /><rect x="10" y="81" width="120" height="39" rx="6" fill="#64748b" fill-opacity=".12" stroke="#94a3b8" /><text x="70" y="105" text-anchor="middle" font-size="11" fill="currentColor">3 Order Items</text><rect x="210" y="81" width="120" height="39" rx="6" fill="#64748b" fill-opacity=".12" stroke="#94a3b8" /><text x="270" y="105" text-anchor="middle" font-size="11" fill="currentColor">2 Payments</text><path d="M70 120 V140 H170 V153 M270 120 V140 H170" fill="none" stroke="currentColor" stroke-opacity=".6" /><rect x="65" y="153" width="210" height="42" rx="7" fill="#dc2626" fill-opacity=".12" stroke="#dc2626" /><text x="170" y="179" text-anchor="middle" font-size="13" font-weight="600" fill="#dc2626">6 Joined Rows - Risk of duplication</text></svg>
```

Multiple one-to-many joins can multiply records and inflate aggregated measures.

### Correct approach

Aggregate each source to the required grain before joining.

```sql
WITH item_totals AS (
    SELECT
        order_id,
        SUM(price) AS product_value
    FROM order_items
    GROUP BY order_id
),
payment_totals AS (
    SELECT
        order_id,
        SUM(payment_value) AS payment_value
    FROM payments
    GROUP BY order_id
)
SELECT
    o.order_id,
    i.product_value,
    p.payment_value
FROM orders AS o
LEFT JOIN item_totals AS i
    ON o.order_id = i.order_id
LEFT JOIN payment_totals AS p
    ON o.order_id = p.order_id;
```

This produces one row per order, assuming `orders.order_id` is unique.

### Concepts students must document

- Analytical grain.
- Join cardinality.
- Eligible population.
- Revenue definition.
- Distinct counts.
- Aggregation level.
- Missing-value treatment.
- Metric reconciliation.

Adding this section substantially improves the technical quality of the project.

---

# 12\. Create reusable analytical views

Instead of repeating complicated eligibility conditions in every query, create documented analytical views.

Example\:

```sql
CREATE OR REPLACE VIEW vw_eligible_order_items AS
SELECT
    o.order_id,
    o.customer_id,
    o.order_purchase_timestamp,
    oi.product_id,
    oi.seller_id,
    oi.price,
    oi.freight_value
FROM orders AS o
INNER JOIN order_items AS oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered';
```

This is an illustrative business rule. Do not assume delivered orders are the correct population for every revenue or order metric.

### Suggested views

```text
vw_order_summary
vw_eligible_order_items
vw_customer_spending
vw_seller_performance
vw_category_revenue
vw_delivery_performance
vw_monthly_sales
```

For each view, document\:

- Purpose.
- Grain.
- Source tables.
- Filters.
- Key columns.
- Business limitations.

This creates a lightweight analytical layer between raw data and business reporting.

---

# 13\. How to display SQL solutions professionally

Avoid submitting a file containing only a query.

Each `.sql` file should have a consistent documentation header.

```sql
/*
Project     : Amazon Brazil SQL Analysis
Question    : Q08
Analysis    : Top 5 Product Categories by Revenue
Department  : Merchandising

Business Objective:
Identify the five highest-performing product categories
to support promotional planning.

Metric:
Eligible product revenue.

Grain:
One row per product category.

Assumptions:
1. Revenue eligibility follows the documented KPI rules.
2. Missing category values are handled consistently.
3. Revenue is calculated from the designated source.
*/

-- SQL solution starts here
```

After the query, optionally include validation comments\:

```sql
/*
Validation:
- Compare category revenue against overall eligible revenue.
- Confirm that joins do not duplicate order items.
- Check how NULL category values are treated.
*/
```

### Standard output for every question

Each question should produce four things\:

1. **Business objective**
2. **SQL query**
3. **Result**
4. **Interpretation**

Example interpretation format\:

```markdown
### Business Interpretation

The analysis identifies the categories contributing the
largest share of eligible product revenue.

### Recommended Action

Prioritize high-performing categories for campaign planning,
while reviewing inventory availability and margin information
before allocating additional promotional budget.

### Limitation

Revenue alone does not establish profitability because
product costs and promotional expenses may be unavailable.
```

Do not write recommendations that claim the data proves something it does not.

---

# 14\. What should the results and final insights look like?

Do not export every raw result to the README. Select a small number of meaningful visuals.

## Recommended executive overview

## Amazon Brazil - Executive Performance Overview

Illustrative dashboard layout · values intentionally omitted

---

**Monthly revenue**

```svg
<svg viewBox="0 0 160 100" width="100%" xmlns="http://www.w3.org/2000/svg"><path d="M10 10 V85 H155" fill="none" stroke="currentColor" stroke-opacity=".4" /><path d="M10 75 L35 65 L60 70 L85 42 L110 48 L135 18 L155 29" fill="none" stroke="#2563eb" stroke-width="2.4" /></svg>
```

Trend analysis

**Category revenue**

Top category comparison

**Payment distribution**

```svg
<svg viewBox="0 0 160 110" width="100%" xmlns="http://www.w3.org/2000/svg"><circle cx="80" cy="55" r="35" fill="none" stroke="#2563eb" stroke-width="18" stroke-dasharray="115 220" transform="rotate(-90 80 55)" /><circle cx="80" cy="55" r="35" fill="none" stroke="#0d9488" stroke-width="18" stroke-dasharray="65 220" stroke-dashoffset="-115" transform="rotate(-90 80 55)" /><circle cx="80" cy="55" r="35" fill="none" stroke="#94a3b8" stroke-width="18" stroke-dasharray="40 220" stroke-dashoffset="-180" transform="rotate(-90 80 55)" /></svg>
```

Payment method mix

**Delivery by state**

Operational comparison

The chart shapes above are placeholders for layout only, not actual findings.

### Recommended visuals

| Analysis | Visual |
|--------|--------|
| Monthly revenue | Line chart |
| Top 5 categories | Horizontal bar chart |
| Payment distribution | Bar or donut chart |
| Seller performance | Ranked bar chart |
| Orders by state | Filled map or bar chart |
| Review score by category | Horizontal bar chart |
| Delivery time | Histogram or box plot |
| Repeat versus new customers | Stacked column chart |
| Revenue concentration | Pareto chart |
| Customer spending | Histogram |

For a SQL-only project, you can export SQL results to CSV and create a limited set of charts in Excel. Power BI is optional, not mandatory.

---

# 15\. Executive insights and recommendations

Create `docs/business_insights.md` with a consistent evidence-based format.

## Recommended insight template

### Insight 01 - Revenue concentration

**Finding\:**
State the actual concentration of revenue across leading categories.

**Evidence\:**
Reference the relevant query, result table and analysis period.

**Business implication\:**
Explain what the concentration means for merchandising or inventory planning.

**Recommendation\:**
Propose a specific action.

**Priority\:** High / Medium / Low.

**Limitation\:**
State any unavailable information that affects the recommendation.

### Example - Illustrative only

| Field | Example |
|--------|--------|
| Finding | Leading categories account for a substantial share of revenue |
| Evidence | Q08 category revenue analysis |
| Implication | Commercial performance may depend on a limited set of categories |
| Recommendation | Prioritize inventory planning for those categories |
| Validation needed | Confirm stock availability, margins and seasonal effects |
| Priority | High |

### Final report should cover five decision areas

1. **Where to invest\:** High-demand states and categories.
2. **Whom to retain\:** High-value and repeat customers.
3. **Which sellers to develop\:** Inactive and above-average sellers.
4. **Where to improve operations\:** Delivery delays and low satisfaction.
5. **What to promote\:** High-performing products and categories.

Recommendations must be populated only after running the queries and inspecting actual results.

---

# 16\. Submission format for students

I recommend maintaining **two versions of the project**\.

## A. Student starter package

```text
amazon-brazil-student-starter/
│
├── README.md
├── data/
│   ├── amazon.sql
│   └── amazon_data_dictionary.txt
│
├── docs/
│   ├── project_brief.md
│   ├── business_questions.md
│   ├── submission_guidelines.md
│   └── evaluation_rubric.md
│
├── templates/
│   ├── query_template.sql
│   ├── kpi_template.md
│   └── insights_template.md
│
└── submission/
    └── README.md
```

The student package should not contain\:

- SQL solutions.
- Final numeric answers.
- Completed insights.
- Query screenshots revealing answers.
- Completed views.

## B. Instructor solution package

```text
amazon-brazil-instructor/
│
├── verified_sql_solutions/
├── expected_outputs/
├── validation_queries/
├── grading_rubric/
├── common_mistakes.md
├── alternative_solutions.md
└── teaching_notes.md
```

Do not publish the instructor solution package in the same public repository used by students before submission.

## C. Final student submission

```text
student-name-amazon-brazil-analysis/
│
├── README.md
├── sql/
│   ├── 01_exploration.sql
│   ├── 02_data_quality.sql
│   ├── 03_sales_analysis.sql
│   ├── 04_customer_analysis.sql
│   ├── 05_seller_analysis.sql
│   ├── 06_product_analysis.sql
│   ├── 07_payment_analysis.sql
│   ├── 08_logistics_analysis.sql
│   └── 09_advanced_analysis.sql
│
├── results/
│   ├── q01.csv
│   ├── q02.csv
│   └── ...
│
├── visuals/
│   ├── revenue_trend.png
│   ├── category_performance.png
│   └── ...
│
├── docs/
│   ├── erd.png
│   ├── kpi_definitions.md
│   ├── data_quality_report.md
│   ├── business_insights.md
│   └── limitations.md
│
└── reports/
    └── executive_summary.pdf
```

## Mandatory student deliverables

| Deliverable | Mandatory |
|--------|--------|
| GitHub repository | Yes |
| README.md | Yes |
| SQL solutions | Yes |
| All 25 core questions | Yes |
| ERD | Yes |
| Data-quality report | Yes |
| KPI definitions | Yes |
| Query results | Yes |
| Business insights | Yes |
| Executive summary PDF | Yes |
| Excel dashboard | Optional |
| Power BI dashboard | Optional |
| Stored procedure | Bonus |
| Query optimization | Advanced bonus |

---

# 17\. Student evaluation rubric

A project should not be graded only by counting how many queries execute without errors.

## Recommended marking scheme - 100 marks

| Evaluation area | Marks |
|--------|--------|
| Database understanding and ERD | 10 |
| Data exploration and quality assessment | 10 |
| SQL correctness | 30 |
| Joins and aggregation accuracy | 10 |
| Advanced SQL techniques | 10 |
| Business metric definitions | 10 |
| Validation and analytical accuracy | 10 |
| Business insights and recommendations | 5 |
| GitHub structure and documentation | 5 |
| **Total** | **100** |

## Question-level marking

For an individual 4-mark SQL question\:

| Criteria | Marks |
|--------|--------|
| Correct tables and relationships | 1 |
| Correct business filtering | 1 |
| Correct aggregation and logic | 1 |
| Correct output and interpretation | 1 |

### Common mistakes that should reduce marks

- Using `COUNT(*)` when distinct orders are required.
- Double-counting revenue through joins.
- Including cancelled orders against the stated metric.
- Using `AVG()` instead of calculating median.
- Treating missing reviews as zero.
- Incorrect handling of ties.
- Ignoring NULL values.
- Hardcoding actual answers.
- Writing non-reproducible queries.
- Providing unsupported business recommendations.

---

# 18\. Project roadmap

I recommend a **10-day implementation roadmap** for an intermediate SQL student.

## Phase 1 - Business understanding and database setup

**Day 1**

- Read project brief.
- Understand stakeholder requirements.
- Import `amazon.sql`\.
- Review data dictionary.
- Identify primary and foreign keys.
- Confirm MySQL version and compatibility.

**Deliverable\:**

```text
Database successfully imported
+ database setup documentation
```

## Phase 2 - Data understanding

**Day 2**

- Explore all tables.
- Count records.
- Identify date ranges.
- Understand relationships.
- Identify analytical grain.
- Create ERD.
- Review order statuses.

**Deliverable\:**

```text
Data overview + ERD + dataset statistics
```

## Phase 3 - Data quality and metric definitions

**Day 3**

- Check NULL values.
- Check duplicates.
- Check orphan records.
- Validate timestamps.
- Check payment and order relationships.
- Define eligible orders.
- Define revenue and AOV.
- Document limitations.

**Deliverable\:**

```text
Data quality report + KPI definitions
```

## Phase 4 - Core SQL analysis

**Day 4-6**

- Complete Q1-Q14.
- Add Q15-Q25.
- Organize scripts by business domain.
- Include query headers.
- Validate intermediate results.
- Export required outputs.

**Deliverable\:**

```text
25 verified SQL analysis questions
```

## Phase 5 - Advanced SQL engineering

**Day 7**

- Create analytical views.
- Refactor repeated subqueries.
- Compare alternative approaches.
- Inspect execution plans.
- Evaluate useful indexes.
- Add optional advanced challenges.

**Deliverable\:**

```text
Reusable views + advanced SQL scripts
```

## Phase 6 - Business interpretation

**Day 8**

- Identify major findings.
- Compare customer and seller performance.
- Analyze category concentration.
- Identify operational risks.
- Develop recommendations.
- Separate facts from assumptions.

**Deliverable\:**

```text
Business insights and recommendations
```

## Phase 7 - Reporting and GitHub

**Day 9**

- Prepare README.
- Add ERD.
- Add selected charts.
- Export executive summary.
- Document setup instructions.
- Clean repository.

**Deliverable\:**

```text
Portfolio-ready GitHub repository
```

## Phase 8 - Testing and final submission

**Day 10**

- Re-import database in a clean environment.
- Run scripts in documented order.
- Verify result reproducibility.
- Check all repository links.
- Review sensitive information.
- Submit repository and report.

**Deliverable\:**

```text
Final validated project submission
```

### Roadmap at a glance

| Phase | Day | Primary output |
|--------|--------|--------|
| Setup | 1 | Working database |
| Exploration | 2 | ERD and overview |
| Quality | 3 | Quality report |
| Core SQL | 4-6 | 25 solutions |
| Advanced SQL | 7 | Views and optimization |
| Insights | 8 | Business findings |
| Documentation | 9 | GitHub and PDF |
| Validation | 10 | Final submission |

---

# 19\. How to make the project stronger than a typical SQL portfolio project

## Improvement 1 - Add a business question hierarchy

Instead of displaying 25 random questions, organize them into six business modules\:

1. Sales and Revenue Intelligence.
2. Customer Intelligence.
3. Seller Intelligence.
4. Product Intelligence.
5. Payment Intelligence.
6. Fulfillment and Customer Experience.

## Improvement 2 - Add acceptance criteria

Every question should have\:

- Objective.
- Expected columns.
- Required metric.
- Filtering rules.
- Output grain.
- Sorting requirements.
- Validation criteria.

This makes the assignment measurable without revealing the solution.

## Improvement 3 - Add alternative SQL approaches

For instructor material, compare\:

| Problem | Approach 1 | Approach 2 |
|--------|--------|--------|
| Products never ordered | LEFT JOIN + IS NULL | NOT EXISTS |
| Above-average sellers | Subquery | CTE |
| Cumulative revenue | Window function | Self join |
| Top products per category | DENSE\_RANK | ROW\_NUMBER |
| Customer segmentation | CASE | NTILE |
| Median delivery time | ROW\_NUMBER | CTE with ranking |
| Period growth | LAG | Self join |

Ask students to explain\:

- Which query is more readable?
- Which handles duplicates correctly?
- Which is easier to maintain?
- What does `EXPLAIN` show?
- Are the outputs equivalent?

Do not assume one syntax is always faster without measuring execution behavior.

## Improvement 4 - Add validation questions

Examples\:

- Does category revenue reconcile with total eligible product revenue?
- Does the sum of payment-method transaction values reconcile with payment totals?
- Are all inactive sellers present in the seller table?
- Are delivery durations non-negative?
- Are customer counts inflated by joins?
- Are monthly order totals consistent with the overall count?

## Improvement 5 - Add business limitations

Include a dedicated section explaining that the analysis may not establish\:

- Profitability without cost data.
- Customer acquisition cost without marketing spend.
- Actual seller registration inactivity if registration dates are unavailable.
- Fulfillment-center investment ROI without capacity and cost data.
- Causal relationships between delivery speed and ratings.
- Present-day performance from historical data alone.

## Improvement 6 - Add a presentation challenge

Require students to present the project in **8-10 slides**\.

| Slide | Content |
|--------|--------|
| 1 | Project title |
| 2 | Business problem |
| 3 | Dataset and ERD |
| 4 | Data quality |
| 5 | Overall sales performance |
| 6 | Customer intelligence |
| 7 | Product and seller intelligence |
| 8 | Delivery and satisfaction |
| 9 | Recommendations |
| 10 | Limitations and next steps |

---

# 20\. Recommended README layout

Your final `README.md` should follow this exact sequence\:

```markdown
# Amazon Brazil - E-commerce Performance & Operations Analysis

## 1. Project Overview

## 2. Business Problem

## 3. Business Objectives

## 4. Dataset Information

## 5. Tools and Technologies

## 6. Database Architecture

## 7. Entity Relationship Diagram

## 8. Data Exploration

## 9. Data Quality Assessment

## 10. KPI Definitions

## 11. SQL Concepts Applied

## 12. Business Analysis

### 12.1 Sales Analysis
### 12.2 Customer Analysis
### 12.3 Seller Analysis
### 12.4 Product Analysis
### 12.5 Payment Analysis
### 12.6 Logistics Analysis

## 13. Key Findings

## 14. Business Recommendations

## 15. Query Optimization

## 16. Limitations

## 17. Repository Structure

## 18. How to Run the Project

## 19. Future Improvements

## 20. References and Dataset Attribution
```

### Recommended GitHub project badges

Keep these factual and simple\:

- MySQL 8.0+
- SQL
- E-commerce Analytics
- Intermediate-Advanced
- 25 Business Questions

Avoid claiming `Production Ready`, `Real Amazon Data` or `100% Accurate` unless you can substantiate those statements.

---

# 21\. Final recommended project scope

| Component | Recommended scope |
|--------|--------|
| Original business questions | 14 |
| Additional mandatory questions | 11 |
| Bonus questions | 5-10 |
| Business modules | 6 |
| Data-quality checks | 10-15 |
| Analytical views | 5-7 |
| KPI definitions | 10-15 |
| Business insights | 5-8 |
| Visualizations | 6-8 |
| Executive summary | 2-3 pages |
| Presentation | 8-10 slides |
| SQL version | MySQL 8.0+ |
| Estimated duration | 10 days |

## My final recommendation

Build this project in **three separate layers**\:

| Layer | Purpose | Audience |
|--------|--------|--------|
| Student Assignment | Business problems without solutions | Students |
| Instructor Handbook | Verified queries, outputs and marking criteria | Trainer |
| Portfolio Project | Complete analysis, insights and documentation | Recruiters |

This prevents the common problem of using the same document as an assignment, answer key and portfolio.

**Implementation decision\:** I have proposed MySQL 8.0+, 25 mandatory questions and a 10-day roadmap based on your SQL teaching context. These are recommended design choices, not verified properties of the supplied database. The actual schema, dataset ownership, SQL compatibility and metric definitions still need verification from `amazon.sql` and `amazon_data_dictionary.txt`\.

The best next step is to inspect those two files and create the **actual project blueprint: table inventory, ERD, relationship mapping, KPI definitions and a final 25-question assignment matched exactly to the available columns**\.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)