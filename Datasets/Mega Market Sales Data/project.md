# Mega Market Sales Analysis (Power BI Project)

## 1. Objective
Mega Market is a grocery retail chain operating in the USA, Mexico and Canada. Management wants one Power BI report that answers:

- How are sales and profit changing from 1997 to 1998?
- Is growth coming from new stores or from existing stores?
- Which products, brands, stores and regions perform best and worst?
- Who are the most valuable customers?
- Where are product returns a problem?

## 2. Dataset
Location: `Datasets/Mega Market Sales Data/raw_files/`

| File | Rows | One row is | Main columns |
|---|---|---|---|
| fact_t97.csv | 86,837 | a 1997 sales line | transaction_date, stock_date, product_id, customer_id, store_id, quantity |
| fact_t98.csv | 182,883 | a 1998 sales line | same as above |
| fact_returns.csv | 7,087 | a return record | return_date, product_id, store_id, quantity |
| dim_product.csv | 1,560 | a product | product_brand, product_name, product_retail_price, product_cost, recyclable, low_fat |
| dim_customer.csv | 10,281 | a customer | city, country, birthdate, gender, yearly_income, member_card, occupation, education |
| dim_stores.csv | 24 | a store | region_id, store_type, store_city, total_sqft, grocery_sqft, first_opened_date |
| dim_regions.csv | 109 | a region | sales_district, sales_region |

### Things to know before you start
- The sales files have no price column. Revenue = quantity × retail price from the product table.
- There is no discount data, so revenue is an estimate at list price.
- There is no order ID. In this project, one **visit** = same customer, same store, same date.
- Returns have no customer ID, so return analysis by customer is not possible.
- Blank values in `recyclable` and `low_fat` are treated as "No" (assumption).
- A few rows are exact duplicates (1 in 1997, 8 in 1998, 5 in returns). Keep them, because there is no line ID to prove they are errors.
- The district "Marida" is a spelling error for "Merida".
- Only 13 stores have sales in 1997, while 24 have sales in 1998. Total growth alone is misleading.

## 3. Level 1: Data Preparation (Power Query)
1. Load all files with **Get Data > Text/CSV**.
2. Set the locale to **English (United States)** for date columns (format is month/day/year).
3. Append `fact_t97` and `fact_t98` into `fact_sales`, then turn off **Enable load** for the two source tables.
4. Set ID, postal code, SKU and phone columns to Text or Whole Number. Use the same type on both sides of each relationship.
5. In `dim_product`, replace blanks in `recyclable` and `low_fat` with 0.
6. In `dim_regions`, replace "Marida" with "Merida".
7. In `dim_customer`, merge first and last name into `full_name` (one last name is blank). Add `age` as of 31 Dec 1998.
8. Add `age_group` (18–29, 30–44, 45–59, 60–74, 75+) using a conditional column.

**Deliverable:** clean tables with correct data types.

## 4. Level 2: Data Model
Create a calendar table (**Modeling > New table**), then mark it as the date table:

```DAX
Calendar =
ADDCOLUMNS (
    CALENDAR ( DATE ( 1997, 1, 1 ), DATE ( 1998, 12, 31 ) ),
    "Year", YEAR ( [Date] ),
    "Quarter", "Q" & ROUNDUP ( MONTH ( [Date] ) / 3, 0 ),
    "Month No", MONTH ( [Date] ),
    "Month", FORMAT ( [Date], "MMM" ),
    "Weekday No", WEEKDAY ( [Date], 2 ),
    "Weekday", FORMAT ( [Date], "DDD" )
)
```

Sort `Month` by `Month No` and `Weekday` by `Weekday No`.

Create these one-to-many, single-direction relationships:

| From (one) | To (many) |
|---|---|
| Calendar[Date] | fact_sales[transaction_date] |
| Calendar[Date] | fact_returns[return_date] |
| dim_product[product_id] | fact_sales and fact_returns |
| dim_stores[store_id] | fact_sales and fact_returns |
| dim_customer[customer_id] | fact_sales |
| dim_regions[region_id] | dim_stores[region_id] |

## 5. Level 3: Basic Measures

### Create a measure table first
1. Go to **Home > Enter data**, name the table `_Measures` and click **Load**.
2. Create all measures in this table. To move an existing measure, select it and set **Measure tools > Home table** to `_Measures`.
3. After adding the first measure, delete `Column1`.

Group measures using **Display folder** (Model view): Sales, Profit, Returns, Customers and Time Intelligence. Calculated columns, such as `Segment`, stay in their own tables.

```DAX
Total Quantity = SUM ( fact_sales[quantity] )

Total Revenue =
SUMX ( fact_sales, fact_sales[quantity] * RELATED ( dim_product[product_retail_price] ) )

Total Cost =
SUMX ( fact_sales, fact_sales[quantity] * RELATED ( dim_product[product_cost] ) )

Gross Profit = [Total Revenue] - [Total Cost]

Profit Margin % = DIVIDE ( [Gross Profit], [Total Revenue] )

Active Customers = DISTINCTCOUNT ( fact_sales[customer_id] )

Visits =
COUNTROWS (
    SUMMARIZE ( fact_sales, fact_sales[customer_id], fact_sales[store_id], fact_sales[transaction_date] )
)

Revenue per Visit = DIVIDE ( [Total Revenue], [Visits] )

Return Quantity = SUM ( fact_returns[quantity] )

Return Value =
SUMX ( fact_returns, fact_returns[quantity] * RELATED ( dim_product[product_retail_price] ) )

Return Rate % = DIVIDE ( [Return Quantity], [Total Quantity] )

Net Revenue = [Total Revenue] - [Return Value]
```

### Check your numbers
| Measure | 1997 | 1998 | Total |
|---|---|---|---|
| Quantity | 266,773 | 566,716 | 833,489 |
| Revenue | 565,238 | 1,199,308 | 1,764,546 |
| Gross Profit | 337,125 | 715,693 | 1,052,819 |
| Return Value | 5,533 | 11,899 | 17,432 |

The source files do not state a currency, so do not add a currency symbol unless you confirm one.

### Build this table in Power BI
1. Add a **Matrix** visual to a report page.
2. Drag `Calendar[Year]` to **Columns** and leave **Rows** empty.
3. Drag `Total Quantity`, `Total Revenue`, `Gross Profit` and `Return Value` to **Values**, in this order.
4. Under **Format visual > Values > Options**, turn on **Switch values to rows**.
5. To shorten a label, double-click the field in the **Values** box and rename it, for example to `Revenue`.
6. In the Data pane, select each measure and use **Measure tools** to add the thousands separator and set decimal places to 0.
7. If the **Total** column is missing, turn on **Column subtotals** in the Format pane.

**If the numbers do not match**
- Same value under both years: check the relationships from `Calendar[Date]` to `fact_sales[transaction_date]` and `fact_returns[return_date]`.
- A blank year column: set both fact date columns to the **Date** type.
- Very different totals: check that each sales file was appended once, and remove any slicers or filters.

**Basic questions**
1. What are total revenue, profit and margin?
2. Which are the top 10 products and brands by revenue?
3. Which country and store type sell the most?
4. What is the monthly sales trend?

## 6. Level 4: Intermediate Analysis

```DAX
Revenue PY = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( 'Calendar'[Date] ) )

YoY Growth % = DIVIDE ( [Total Revenue] - [Revenue PY], [Revenue PY] )

Revenue YTD = TOTALYTD ( [Total Revenue], 'Calendar'[Date] )

Revenue 3M Avg =
AVERAGEX (
    DATESINPERIOD ( 'Calendar'[Date], MAX ( 'Calendar'[Date] ), -3, MONTH ),
    [Total Revenue]
)

Revenue per Sq Ft = DIVIDE ( [Total Revenue], SUM ( dim_stores[total_sqft] ) )

Product Rank = 
IF (
    HASONEVALUE ( dim_product[product_name] ),
    RANKX ( ALLSELECTED ( dim_product[product_name] ), [Total Revenue] )
)
```

The 3-month average covers fewer months at the start of 1997.

**Questions**
1. Which months and weekdays are strongest?
2. Which stores earn the most per square foot?
3. Which brands have high revenue but low margin?
4. Which products and stores have the highest return rate? Filter out very low sales volumes.
5. Do recyclable and low-fat products sell differently?
6. How does spending differ by income, age group, occupation and member card?
7. How many days pass between stock date and sale date? (1 to 7 days; this is not the same as current inventory.)

## 7. Level 5: Advanced Analysis

### 7.1 Same-store sales growth
Compares only stores that sold in both years. Use it with a single year selected (1998).

```DAX
Same Store Revenue =
SUMX (
    VALUES ( dim_stores[store_id] ),
    VAR CY = [Total Revenue]
    VAR PY = [Revenue PY]
    RETURN IF ( CY > 0 && PY > 0, CY )
)

Same Store Revenue PY =
SUMX (
    VALUES ( dim_stores[store_id] ),
    VAR CY = [Total Revenue]
    VAR PY = [Revenue PY]
    RETURN IF ( CY > 0 && PY > 0, PY )
)

Same Store Growth % =
DIVIDE ( [Same Store Revenue] - [Same Store Revenue PY], [Same Store Revenue PY] )
```

Expected result for 1998: 13 comparable stores and about **8.4%** growth. Total revenue grew about 112%, mostly because of stores with no 1997 sales.

### 7.2 Pareto and ABC analysis

```DAX
Cumulative Revenue % =
VAR Current = [Total Revenue]
VAR Products =
    ADDCOLUMNS ( ALLSELECTED ( dim_product[product_name] ), "@Rev", [Total Revenue] )
RETURN
    DIVIDE (
        SUMX ( FILTER ( Products, [@Rev] >= Current ), [@Rev] ),
        SUMX ( Products, [@Rev] )
    )

ABC Class =
SWITCH (
    TRUE (),
    [Cumulative Revenue %] <= 0.70, "A",
    [Cumulative Revenue %] <= 0.90, "B",
    "C"
)
```

Use these in a table with `product_name`.

### 7.3 RFM customer segmentation
Create a calculated table:

```DAX
RFM =
VAR LastDate = MAX ( fact_sales[transaction_date] )
VAR Base =
    ADDCOLUMNS (
        VALUES ( fact_sales[customer_id] ),
        "Recency", DATEDIFF ( CALCULATE ( MAX ( fact_sales[transaction_date] ) ), LastDate, DAY ),
        "Frequency", [Visits],
        "Monetary", [Total Revenue]
    )
RETURN
    ADDCOLUMNS (
        Base,
        "R", SWITCH ( TRUE (), [Recency] <= PERCENTILEX.INC ( Base, [Recency], 0.33 ), 3,
                              [Recency] <= PERCENTILEX.INC ( Base, [Recency], 0.66 ), 2, 1 ),
        "F", SWITCH ( TRUE (), [Frequency] >= PERCENTILEX.INC ( Base, [Frequency], 0.66 ), 3,
                              [Frequency] >= PERCENTILEX.INC ( Base, [Frequency], 0.33 ), 2, 1 ),
        "M", SWITCH ( TRUE (), [Monetary] >= PERCENTILEX.INC ( Base, [Monetary], 0.66 ), 3,
                              [Monetary] >= PERCENTILEX.INC ( Base, [Monetary], 0.33 ), 2, 1 )
    )
```

Relate `RFM[customer_id]` to `dim_customer[customer_id]` (one-to-one, both directions). Then add a column in `RFM`:

```DAX
Segment =
SWITCH (
    TRUE (),
    RFM[R] = 3 && RFM[F] = 3 && RFM[M] = 3, "Champions",
    RFM[F] = 3, "Loyal",
    RFM[R] = 1 && RFM[M] = 3, "At Risk, High Value",
    RFM[R] = 3 && RFM[F] = 1, "Recent, Low Frequency",
    RFM[R] = 1, "Inactive",
    "Regular"
)
```

This table is fixed at refresh time and does not change with slicers.

### 7.4 Advanced Power BI features
- **What-if parameter:** change price by -10% to +10% and show the revenue effect, assuming quantity stays the same.
- **Field parameter:** switch a chart between revenue, profit and quantity.
- **Drill-through:** from any visual to a store or product detail page.
- **Tooltip page:** show a small trend chart on hover.
- **Bookmarks:** reset filters and toggle chart or table view.
- **Row-level security:** create a role with `[sales_region] = "North West"` on `dim_regions`.
- **AI visuals:** decomposition tree for profit and key influencers for customer spend.

## 8. Report Pages

| Page | Visuals |
|---|---|
| 1. Executive Summary | KPI cards, monthly trend, revenue by country, year slicer |
| 2. Sales and Growth | YoY and same-store growth, matrix by region and store |
| 3. Products | Top and bottom 10, Pareto chart, margin vs revenue scatter |
| 4. Customers | RFM segments, income and age analysis, member card mix |
| 5. Stores | Map, revenue per sq ft, store ranking |
| 6. Returns | Return rate by product and store, monthly return trend |

Design rules: use one theme, place KPIs at the top, give every chart a clear title, and keep 4 to 6 visuals per page.

## 9. Final Deliverables
- `mega_market.pbix`
- Screenshots of each report page
- `insights.md` with 5 to 8 findings. For each: **finding, evidence, recommended action**
- A short note on assumptions and data limits (section 2)

## 10. Checklist
- [ ] Totals match the "Check your numbers" table
- [ ] Date table is marked
- [ ] No unintended both-direction relationships
- [ ] Measures are formatted and kept in the `_Measures` table
- [ ] Slicers, drill-through and security role are tested
- [ ] Insights are written in plain language
