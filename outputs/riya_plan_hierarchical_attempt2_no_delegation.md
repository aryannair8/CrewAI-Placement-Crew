**2‑Week Study Plan for Riya (≈ 3 hrs / day)**  

---

## Week 1  

| Day | Topic & Learning Focus | Practice Task (≈ 3 hrs) |
|-----|------------------------|--------------------------|
| **Day 1** | **SQL – Introduction to JOINs** (INNER & LEFT) | Load two sample tables (e.g., `employees` & `departments`). Write INNER and LEFT JOIN queries, verify results by counting rows and checking matched vs. unmatched records. |
| **Day 2** | **SQL – Advanced JOINs** (RIGHT, FULL, SELF‑JOIN) | Using the same sample data, create RIGHT and FULL OUTER JOIN queries. Perform a SELF‑JOIN to find employees who share the same manager. |
| **Day 3** | **SQL – GROUP BY Enhancements** (HAVING, multiple aggregations) | Write queries that group sales data by region and product, apply HAVING to filter groups with revenue > $10k, and calculate SUM, AVG, COUNT in one query. |
| **Day 4** | **SQL – Window Functions** (ROW_NUMBER, RANK, LAG/LEAD, cumulative sums) | On a transactions table, generate a ranking of customers by total spend, compute month‑over‑month sales using LAG, and create a running total with `SUM() OVER (ORDER BY date)`. |
| **Day 5** | **Python – pandas Basics** (DataFrames, reading CSV/Excel) | Install pandas, load a CSV file into a DataFrame, inspect head/tail, data types, and save a filtered subset back to a new CSV. |
| **Day 6** | **pandas – Filtering & Selecting** (boolean indexing, `.loc`, `.iloc`) | Using the DataFrame from Day 5, practice filtering rows by conditions, selecting specific columns, and slicing rows with `.iloc`. |
| **Day 7** | **pandas – Grouping & Aggregation** | Perform `groupby` on a categorical column (e.g., department) and compute sum, mean, and count. Create a pivot‑style summary using `pivot_table`. |
| **Day 8** | **pandas – Merging & Joining** (inner, left, outer) | Load a second DataFrame (e.g., employee salaries) and merge it with the first on employee ID using different join types. Resolve duplicate columns and verify row counts. |
| **Day 9** | **Statistics – Descriptive Measures** (mean, median, mode, variance, std‑dev) | Using a small dataset (e.g., test scores), calculate each measure manually in Python (with `numpy`) and with pandas `.describe()`. Interpret the results. |
| **Day 10** | **Statistics – Distributions & A/B Testing Basics** | Simulate two groups of conversion rates, plot histograms, compute confidence intervals, and perform a simple two‑sample t‑test (or proportion test) in Python. Summarize findings in a short report. |
| **Day 11** | **Advanced Excel – Pivot Tables & Slicers** | Import a sample sales workbook, create a pivot table summarizing sales by region and product, add slicers for date and region, and format the report. |
| **Day 12** | **Advanced Excel – Lookup Functions** (VLOOKUP, XLOOKUP, INDEX‑MATCH) | Build a lookup table linking employee IDs to departments. Practice VLOOKUP, then replace with XLOOKUP and INDEX‑MATCH for dynamic ranges. Add an array formula to calculate total sales per department. |
| **Day 13** | **Data Visualization – Power BI Intro** (Connecting data, basic charts) | Install Power BI Desktop, import the CSV used in pandas, create a simple bar chart and a line chart, and apply basic filters. |
| **Day 14** | **Data Visualization – Power BI Dashboard** (Interactive elements) | Build a one‑page dashboard combining the charts, add slicers for date and category, and publish (or export) the report as a PDF. Write a 2‑sentence insight summary based on the visualized data. |

---

## Final Checklist  

- **SQL**: Able to write INNER, LEFT, RIGHT, FULL, SELF‑JOINs; use HAVING; apply multiple aggregations; implement ROW_NUMBER, RANK, LAG/LEAD, cumulative sums.  
- **Python (pandas + numpy)**: Load/save CSV/Excel, filter/select data, group & aggregate, create pivot tables, merge/join DataFrames, perform basic vectorised calculations.  
- **Statistics**: Compute descriptive statistics, understand normal distribution, construct confidence intervals, conduct a simple A/B test (t‑test or proportion test).  
- **Advanced Excel**: Build pivot tables with slicers, master VLOOKUP/XLOOKUP/INDEX‑MATCH, write array formulas, create dynamic dashboards.  
- **Power BI**: Connect to CSV/Excel, design basic charts, assemble an interactive dashboard with filters/slicers.  

*When each bullet is ticked off, Riya will have covered the high‑priority data‑analysis skill set needed for entry‑level analyst roles.*