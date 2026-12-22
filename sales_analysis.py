import pandas as pd

# ==========================================
# Step 1: Load the Dataset
# ==========================================
file_path = "sales_data.csv"
df = pd.read_csv(file_path)

print("=" * 50)
print("          SALES DATA ANALYSIS REPORT")
print("=" * 50)

# ==========================================
# Step 2: Explore the Data
# ==========================================
print("\n--- 1. Dataset Overview ---")
print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
print(f"Columns: {', '.join(df.columns)}")
print("\nData Types:")
print(df.dtypes)
print("\nFirst 5 Rows:")
print(df.head())

# ==========================================
# Step 3: Clean the Data
# ==========================================
print("\n--- 2. Data Cleaning ---")
missing_before = df.isnull().sum().sum()
duplicates_before = df.duplicated().sum()

print(f"Missing values found: {missing_before}")
print(f"Duplicate rows found: {duplicates_before}")

# Remove duplicate rows if any exist
df = df.drop_duplicates()

# Handle missing values appropriately
# Fill missing numeric columns with 0 or median, and text columns with 'Unknown'
for col in df.columns:
    if df[col].isnull().any():
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna("Unknown")

print(f"Missing values after cleaning: {df.isnull().sum().sum()}")
print(f"Rows remaining after cleaning: {len(df)}")

# ==========================================
# Step 4: Calculate Key Sales Metrics
# ==========================================
total_revenue = df["Total_Sales"].sum()
total_quantity = df["Quantity"].sum()
avg_order_value = df["Total_Sales"].mean()
highest_sale = df["Total_Sales"].max()
lowest_sale = df["Total_Sales"].min()

# Best-selling product by revenue
revenue_by_product = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)
best_product_revenue = revenue_by_product.index[0]
best_product_revenue_val = revenue_by_product.iloc[0]

# Best-selling product by quantity sold
qty_by_product = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
best_product_qty = qty_by_product.index[0]
best_product_qty_val = qty_by_product.iloc[0]

# Top-performing region by revenue
revenue_by_region = df.groupby("Region")["Total_Sales"].sum().sort_values(ascending=False)
top_region = revenue_by_region.index[0]
top_region_val = revenue_by_region.iloc[0]

# ==========================================
# Step 5: Display Formatted Report
# ==========================================
print("\n--- 3. Key Sales Metrics ---")
print(f"Total Revenue       : ₹{total_revenue:,.2f}")
print(f"Total Units Sold    : {total_quantity}")
print(f"Average Order Value : ₹{avg_order_value:,.2f}")
print(f"Highest Single Sale : ₹{highest_sale:,.2f}")
print(f"Lowest Single Sale  : ₹{lowest_sale:,.2f}")

print("\n--- 4. Best-Selling Product & Top Region ---")
print(f"Top Product (by Revenue)  : {best_product_revenue} (₹{best_product_revenue_val:,.2f})")
print(f"Top Product (by Quantity) : {best_product_qty} ({best_product_qty_val} units)")
print(f"Top Region (by Revenue)   : {top_region} (₹{top_region_val:,.2f})")

print("\n--- 5. Revenue Breakdown by Product ---")
for product, rev in revenue_by_product.items():
    print(f"  {product:<15}: ₹{rev:,.2f}")

print("\n--- 6. Revenue Breakdown by Region ---")
for region, rev in revenue_by_region.items():
    print(f"  {region:<15}: ₹{rev:,.2f}")

print("\n" + "=" * 50)
print("Analysis Complete!")
print("=" * 50)