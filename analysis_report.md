# Sales Data Analysis Report

## 1. Project Overview
This project analyzes a retail sales dataset (`sales_data.csv`, 100 rows and 7 columns) using Python and the `pandas` library to calculate key revenue metrics, identify top-performing products and regions, and summarize actionable business insights.

## 2. Setup Instructions
1. Ensure Python 3.10+ is installed.
2. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the analysis script:
   ```bash
   python sales_analysis.py
   ```

## 3. Code Structure
```text
week3-sales-analysis/
├── sales_analysis.py      # Main Python script for loading, cleaning, and analyzing data
├── sales_data.csv         # Raw sales dataset
├── analysis_report.md     # Documentation, methodology, and findings
├── requirements.txt       # Project dependencies
└── screenshot.png         # Terminal output screenshot
```

## 4. Technical Details & Methodology
* **Data Loading:** Loaded `sales_data.csv` into a `pandas.DataFrame` using `pd.read_csv()`.
* **Data Exploration:** Inspected dataset dimensions (`shape`), column names, data types (`dtypes`), and sample rows (`head()`).
* **Data Cleaning:** Checked for missing values (`isnull().sum()`) and duplicates (`duplicated().sum()`). Removed any duplicate rows and handled missing values by filling numeric columns with the median and categorical columns with `"Unknown"`.
* **Aggregation & Metrics:** Used vectorized column operations (`sum()`, `mean()`, `max()`, `min()`) and `groupby()` aggregations sorted in descending order to rank products and regions.

## 5. Key Findings
| Metric | Value |
| :--- | :--- |
| **Total Revenue** | ₹12,365,048.00 |
| **Total Units Sold** | 478 |
| **Average Order Value** | ₹123,650.48 |
| **Highest Single Sale** | ₹373,932.00 |
| **Lowest Single Sale** | ₹6,540.00 |
| **Top Product (by Revenue)** | Laptop (₹3,889,210.00) |
| **Top Product (by Quantity)** | Laptop (136 units) |
| **Top Region (by Revenue)** | North (₹3,983,635.00) |

### Revenue Breakdown by Product
* **Laptop:** ₹3,889,210.00
* **Tablet:** ₹2,884,340.00
* **Phone:** ₹2,859,394.00
* **Headphones:** ₹1,384,033.00
* **Monitor:** ₹1,348,071.00

### Revenue Breakdown by Region
* **North:** ₹3,983,635.00
* **South:** ₹3,737,852.00
* **East:** ₹2,519,639.00
* **West:** ₹2,123,922.00

## 6. Key Insights
* **Laptops drive revenue:** Laptops are the top-selling product both by total revenue (₹3,889,210.00) and by units sold (136 units).
* **Strong regional spread:** The North region leads in revenue (₹3,983,635.00), closely followed by the South (₹3,737,852.00), while the West region trails at ₹2,123,922.00 and offers the biggest opportunity for targeted growth.
* **Accessories lag behind core devices:** Monitors (₹1,348,071.00) and Headphones (₹1,384,033.00) generate significantly less revenue than Laptops, Tablets, and Phones, suggesting potential for bundle promotions.

## 7. Testing Evidence & Visual Documentation
* Verified that `sales_analysis.py` executes without errors on Python 3.10 with `pandas 2.3.3`.
* Confirmed all product revenues sum up to the total revenue (`₹12,365,048.00`) and all regional revenues match the same total.

![Terminal Output](screenshot.png)
