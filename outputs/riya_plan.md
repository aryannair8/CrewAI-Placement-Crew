## Week 1  

| Day | Topic & Learning Goal | Hands‑on Practice (≈ 3 hrs) |
|-----|-----------------------|-----------------------------|
| **Day 1** | **SQL – Join fundamentals** (INNER, LEFT, RIGHT) | Load two CSV tables into a local SQLite DB, write queries that join them using each join type, and export the results to CSV. |
| **Day 2** | **SQL – UNION & Sub‑queries** | Create a small “sales” and “returns” table, use UNION ALL to combine them, then write a correlated sub‑query to pull the latest order per customer. |
| **Day 3** | **SQL – Window functions – basics** (OVER, ROW_NUMBER) | Using the same DB, add a “rank” column with `ROW_NUMBER() OVER (ORDER BY amount DESC)` and compute running totals with `SUM() OVER (PARTITION BY region ORDER BY date)`. |
| **Day 4** | **SQL – Advanced window functions** (PARTITION BY, LAG/LEAD) | Write queries that calculate month‑over‑month growth with `LAG()`, and a “top‑3 products per category” query using `ROW_NUMBER()` partitioned by category. |
| **Day 5** | **Python – Intro to NumPy** (arrays, vectorised ops) | Install NumPy, create arrays, perform element‑wise arithmetic, compute basic stats (`mean`, `std`), and solve a small “sales‑growth” calculation without loops. |
| **Day 6** | **Python – pandas basics** (Series, DataFrames, I/O) | Load the CSVs used in SQL days into pandas (`read_csv`), explore `.head()`, `.info()`, and save a cleaned version with `to_csv`. |
| **Day 7** | **pandas – Filtering, grouping & aggregation** | Perform `df[df['region']=='East']`, group by `product` and compute sum/average sales, then pivot with `pivot_table`. |
| **Day 8** | **pandas – Merging & advanced manipulation** | Replicate the SQL joins using `pd.merge` (inner, left, right), practice `concat`/`union`, and reshape data with `melt` and `pivot`. |

## Week 2  

| Day | Topic & Learning Goal | Hands‑on Practice (≈ 3 hrs) |
|-----|-----------------------|-----------------------------|
| **Day 9** | **Power BI – Getting started** (install, UI, connecting data) | Import the cleaned CSVs, create a simple data model, and build a basic report page with a table and a bar chart. |
| **Day 10** | **Power BI – Visualisation fundamentals** (charts, slicers, filters) | Add line, stacked column, and map visuals; use slicers to filter by date and region; apply conditional formatting. |
| **Day 11** | **Power BI – Calculated columns & measures** (DAX basics) | Write DAX formulas for `Total Sales`, `YoY Growth`, and a dynamic rank measure; embed them in a dashboard with tooltips. |
| **Day 12** | **Advanced Excel – Pivot tables & look‑ups** | Build a pivot table from the same CSV data, add slicers, create calculated fields; practice VLOOKUP/XLOOKUP and INDEX‑MATCH to enrich a sheet. |
| **Day 13** | **Basic Statistics – Descriptive metrics** | Using pandas/NumPy, compute mean, median, mode, variance, and standard deviation for sales; plot a histogram and a box‑plot in Power BI. |
| **Day 14** | **Basic Statistics – Hypothesis testing & A/B design** | Simulate two groups of conversion data, run a two‑sample t‑test in Python (`scipy.stats.ttest_ind`), interpret p‑value, and draft a one‑page A/B test plan. |

---

### Final Checklist  

- [ ] Can write **SQL joins** (inner/left/right) and **UNION/sub‑queries** confidently.  
- [ ] Able to use **window functions** (`ROW_NUMBER`, `LAG/LEAD`, `PARTITION BY`).  
- [ ] Comfortable with **NumPy arrays** and vectorised calculations.  
- [ ] Proficient in **pandas**: loading data, filtering, grouping, merging, and reshaping.  
- [ ] Built a **Power BI dashboard** with multiple visual types, slicers, and DAX measures.  
- [ ] Created **Excel pivot tables**, used **VLOOKUP/XLOOKUP/INDEX‑MATCH**, and applied conditional formatting.  
- [ ] Understands core **descriptive statistics** and can compute them in Python.  
- [ ] Can design and evaluate a simple **A/B test** using hypothesis testing.  

*After completing the 14‑day plan, Riya will have closed the high‑priority gaps and gained a functional foundation in the medium‑priority skills, ready to tackle real‑world data‑analysis projects.*