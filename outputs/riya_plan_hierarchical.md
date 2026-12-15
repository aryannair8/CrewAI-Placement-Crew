## 📚 2‑Week Study Plan for Riya  

**Goal:** Close the high‑priority skill gaps (SQL joins & window functions, Python pandas/numpy, basic statistics & A/B testing) and get hands‑on exposure to data‑visualisation tools and advanced Excel.  
**Time:** ~3 hours per day  

---

### **Week 1 – Data Foundations (SQL → Python)**  

| Day | Topic & Learning Focus | Practical Task (≈ 3 hrs) |
|-----|------------------------|--------------------------|
| **Day 1** | **SQL – Review & Inner/Left Joins** | Refresh SELECT, WHERE, GROUP BY on the “Chinook” sample DB. Write **5 inner‑join** and **5 left‑join** queries joining `Customers`, `Invoices`, and `InvoiceLines`. Verify results with a quick spreadsheet export. |
| **Day 2** | **SQL – Right/Full Outer Joins & Self‑Joins** | Study syntax for RIGHT/FULL OUTER joins (PostgreSQL/SQL Server). Build **3 right‑join** and **2 full‑outer‑join** queries on a “Sales” dataset (orders ↔ returns). Create a **self‑join** to find duplicate customer records. |
| **Day 3** | **SQL – UNION, INTERSECT, EXCEPT** | Learn set operators and when to use them. Write **2 UNION ALL**, **1 INTERSECT**, and **1 EXCEPT** queries combining `OnlineOrders` and `InStoreOrders`. |
| **Day 4** | **SQL – Window Functions (PARTITION BY, ORDER BY)** | Watch a 20‑min tutorial on `ROW_NUMBER()`, `RANK()`, `SUM() OVER()`. Implement **3 window‑function** queries: running total of sales, ranking customers by spend, and moving average of daily revenue. |
| **Day 5** | **SQL – Advanced Window Functions & CTEs** | Practice `LAG()`, `LEAD()`, `NTILE()`. Write a query using a **CTE** to calculate month‑over‑month growth with `LAG()`. Export results and create a quick bar chart in Excel to visualise growth. |
| **Day 6** | **Python – NumPy Basics** | Install Anaconda, open Jupyter Notebook. Follow a NumPy cheat‑sheet: create arrays, slicing, broadcasting. **Task:** Solve 5 small problems (e.g., compute row‑wise means, element‑wise multiplication, reshape a 1‑D array to 2‑D). |
| **Day 7** | **Python – pandas Intro (Series & DataFrames)** | Load the CSV version of the “Chinook” DB into a DataFrame. Practice selecting columns, filtering rows, and basic aggregation (`groupby`). **Task:** Re‑create one of the Day 2 SQL join results using `merge`. |
| **Day 8** | **pandas – Data Cleaning & Transformation** | Handle missing values (`fillna`, `dropna`), datatype conversion, and duplicate removal. **Task:** Clean a messy “CustomerFeedback” CSV (nulls, inconsistent dates) and produce a tidy DataFrame. |
| **Day 9** | **pandas – Advanced Indexing & Multi‑Index** | Learn `.loc`, `.iloc`, boolean indexing, and hierarchical indexing. **Task:** Build a multi‑index DataFrame for sales by `Region → Product → Month` and retrieve a slice (e.g., all sales for “East” region in Q1). |
| **Day 10** | **pandas – Time Series & Grouped Operations** | Parse dates, set index, resample, rolling windows. **Task:** Using a “WebTraffic” dataset, compute daily visitors, 7‑day rolling average, and month‑end totals; plot the series with Matplotlib. |

---

### **Week 2 – Statistics, Visualisation & Polish**

| Day | Topic & Learning Focus | Practical Task (≈ 3 hrs) |
|-----|------------------------|--------------------------|
| **Day 11** | **Basic Statistics – Descriptive Measures** | Review mean, median, mode, variance, std‑dev, percentiles. Using pandas, calculate these metrics for the “Sales” dataset (overall & per product). |
| **Day 12** | **A/B Testing & Hypothesis Testing** | Learn concepts: null hypothesis, p‑value, confidence interval, t‑test, chi‑square. **Task:** Simulate an A/B test (e.g., two landing‑page versions) with synthetic data; run an independent‑samples t‑test in Python (`scipy.stats.ttest_ind`) and interpret the result. |
| **Day 13** | **Data Visualisation – Power BI (or Tableau) Intro** | Install Power BI Desktop (free) and connect to the cleaned “Sales” CSV. Build a **simple dashboard**: (1) bar chart of sales by product, (2) line chart of monthly revenue, (3) slicer for region. Export the report as a PDF. |
| **Day 14** | **Advanced Excel – PivotTables, Power Query, & Dashboard** | Refresh PivotTable creation, calculated fields, and slicers. Use Power Query to import the same “Sales” CSV, perform a merge (like SQL join) and clean data. **Task:** Assemble a one‑page Excel dashboard mirroring the Power BI visuals (sales by product, trend line, region filter). |

---

## ✅ Final Checklist – What Riya Will Have Accomplished  

- **SQL:** Comfortable writing inner, left, right, full, self‑joins; set operators; CTEs; and window functions (ROW_NUMBER, RANK, LAG/LEAD, running totals).  
- **Python:** Proficient with NumPy arrays and core pandas operations (loading, cleaning, merging, multi‑indexing, time‑series).  
- **Statistics:** Able to compute descriptive stats, conduct a basic A/B test, and interpret p‑values/confidence intervals.  
- **Data Visualisation:** Built a functional Power BI (or Tableau) dashboard and an equivalent Excel dashboard using PivotTables & Power Query.  
- **Portfolio Mini‑Project:** A combined “Sales Analysis” mini‑project (SQL → pandas → stats → visualisation) that can be showcased in interviews or a portfolio.  

*Riya now has a solid, job‑ready foundation in data‑analysis tools and techniques.* 🚀