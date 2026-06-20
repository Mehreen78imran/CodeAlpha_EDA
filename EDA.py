import pandas as pd
import os

# =========================================================
# CONFIG
# =========================================================
FILE_NAME = "sales_data.csv"
CLEANED_FILE = "cleaned_sales_data.csv"
REPORT_FILE = "eda_report.txt"

# =========================================================
# AUTO-CREATE SAMPLE DATASET IF FILE DOES NOT EXIST
# =========================================================
def create_sample_dataset(file_path):
    """
    Creates a sample sales dataset automatically
    if sales_data.csv is not found.
    """
    sample_data = [
        [1001, "Laptop", "Electronics", 80000, 1, "Lahore", "2024-01-10"],
        [1002, "Mouse", "Electronics", 2500, 2, "Karachi", "2024-01-11"],
        [1003, "Keyboard", "Electronics", 4500, 1, "Islamabad", "2024-01-12"],
        [1004, "Chair", "Furniture", 12000, 1, "Faisalabad", "2024-01-12"],
        [1005, "Desk", "Furniture", 25000, 1, "Lahore", "2024-01-13"],
        [1006, "Headphones", "Electronics", 7000, 3, "Karachi", "2024-01-13"],
        [1007, "Notebook", "Stationery", 300, 10, "Faisalabad", "2024-01-14"],
        [1008, "Pen", "Stationery", 100, 20, "Islamabad", "2024-01-14"],
        [1009, "Monitor", "Electronics", 35000, 1, "Lahore", "2024-01-15"],
        [1010, "Table", "Furniture", 18000, 1, "Karachi", "2024-01-15"],
        [1011, "Laptop", "Electronics", 80000, 1, "Lahore", "2024-01-16"],
        [1012, "Mouse", "Electronics", 2500, 4, "Faisalabad", "2024-01-16"],
        [1013, "Notebook", "Stationery", 300, 15, "Karachi", "2024-01-17"],
        [1014, "Desk", "Furniture", 25000, 1, "Islamabad", "2024-01-17"],
        [1015, "Headphones", "Electronics", 7000, 2, "Lahore", "2024-01-18"]
    ]

    columns = ["OrderID", "Product", "Category", "Price", "Quantity", "City", "Date"]
    df = pd.DataFrame(sample_data, columns=columns)
    df.to_csv(file_path, index=False)
    print(f"Sample dataset created automatically: {file_path}")

# =========================================================
# LOAD DATA
# =========================================================
def load_data(file_path):
    """
    Load dataset. If file does not exist, create sample dataset first.
    """
    if not os.path.exists(file_path):
        print(f"'{file_path}' not found. Creating sample dataset...")
        create_sample_dataset(file_path)

    try:
        df = pd.read_csv(file_path)
        print(f"Dataset loaded successfully from '{file_path}'")
        return df
    except Exception as e:
        raise Exception(f"Error loading CSV file: {e}")

# =========================================================
# CLEAN DATA
# =========================================================
def clean_data(df):
    """
    Clean dataset:
    - remove duplicates
    - remove missing critical values
    - convert datatypes
    - remove invalid numeric rows
    - create Revenue column
    """
    print("\n" + "=" * 70)
    print("DATA CLEANING")
    print("=" * 70)

    original_shape = df.shape

    # Duplicate count
    duplicates = df.duplicated().sum()
    print(f"Duplicate rows found: {duplicates}")
    df = df.drop_duplicates().copy()

    # Missing values before cleaning
    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    # Drop rows with missing critical columns
    critical_columns = ["OrderID", "Product", "Category", "Price", "Quantity", "City", "Date"]
    df = df.dropna(subset=critical_columns).copy()

    # Convert numeric columns safely
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Remove rows where conversion failed
    df = df.dropna(subset=["Price", "Quantity", "Date"]).copy()

    # Keep only valid numeric values
    df = df[(df["Price"] >= 0) & (df["Quantity"] >= 0)].copy()

    # Convert datatypes
    df["Price"] = df["Price"].astype(float)
    df["Quantity"] = df["Quantity"].astype(int)

    # Create Revenue column
    df["Revenue"] = df["Price"] * df["Quantity"]

    # Missing values after cleaning
    print("\nMissing values after cleaning:")
    print(df.isnull().sum())

    print(f"\nOriginal shape: {original_shape}")
    print(f"Cleaned shape: {df.shape}")
    print(f"Rows removed during cleaning: {original_shape[0] - df.shape[0]}")

    return df

# =========================================================
# DATASET OVERVIEW
# =========================================================
def dataset_overview(df):
    """
    Print basic dataset overview.
    """
    print("\n" + "=" * 70)
    print("DATASET OVERVIEW")
    print("=" * 70)

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

# =========================================================
# DESCRIPTIVE ANALYSIS
# =========================================================
def descriptive_analysis(df):
    """
    Print descriptive statistics and key metrics.
    """
    print("\n" + "=" * 70)
    print("DESCRIPTIVE ANALYSIS")
    print("=" * 70)

    print("\nDescriptive statistics:")
    print(df.describe(include="all"))

    total_revenue = df["Revenue"].sum()
    total_orders = df["OrderID"].nunique()
    total_products = df["Product"].nunique()
    total_cities = df["City"].nunique()
    avg_order_value = total_revenue / total_orders if total_orders else 0

    print("\nKey Metrics:")
    print(f"Total Revenue: {total_revenue:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Unique Products: {total_products}")
    print(f"Cities Covered: {total_cities}")
    print(f"Average Order Value: {avg_order_value:,.2f}")

# =========================================================
# BUSINESS INSIGHTS
# =========================================================
def business_insights(df):
    """
    Generate grouped business insights.
    """
    print("\n" + "=" * 70)
    print("BUSINESS INSIGHTS")
    print("=" * 70)

    # Revenue by Category
    revenue_by_category = (
        df.groupby("Category", as_index=False)["Revenue"]
        .sum()
        .sort_values(by="Revenue", ascending=False)
    )
    print("\nRevenue by Category:")
    print(revenue_by_category)

    # Revenue by City
    revenue_by_city = (
        df.groupby("City", as_index=False)["Revenue"]
        .sum()
        .sort_values(by="Revenue", ascending=False)
    )
    print("\nRevenue by City:")
    print(revenue_by_city)

    # Quantity by Product
    quantity_by_product = (
        df.groupby("Product", as_index=False)["Quantity"]
        .sum()
        .sort_values(by="Quantity", ascending=False)
    )
    print("\nQuantity Sold by Product:")
    print(quantity_by_product)

    # Revenue by Product
    top_products_by_revenue = (
        df.groupby("Product", as_index=False)["Revenue"]
        .sum()
        .sort_values(by="Revenue", ascending=False)
    )
    print("\nTop Products by Revenue:")
    print(top_products_by_revenue)

    # Monthly Revenue
    temp_df = df.copy()
    temp_df["Month"] = temp_df["Date"].dt.to_period("M").astype(str)
    monthly_revenue = (
        temp_df.groupby("Month", as_index=False)["Revenue"]
        .sum()
        .sort_values(by="Month")
    )
    print("\nMonthly Revenue:")
    print(monthly_revenue)

    return {
        "revenue_by_category": revenue_by_category,
        "revenue_by_city": revenue_by_city,
        "quantity_by_product": quantity_by_product,
        "top_products_by_revenue": top_products_by_revenue,
        "monthly_revenue": monthly_revenue
    }

# =========================================================
# SAVE CLEANED DATA
# =========================================================
def save_cleaned_data(df, file_name=CLEANED_FILE):
    """
    Save cleaned dataset to CSV.
    """
    try:
        df.to_csv(file_name, index=False)
        print(f"\nCleaned dataset saved successfully as '{file_name}'")
    except Exception as e:
        print(f"Error saving cleaned dataset: {e}")

# =========================================================
# SAVE REPORT
# =========================================================
def save_report(df, insights, file_name=REPORT_FILE):
    """
    Save full EDA report to a text file.
    """
    try:
        with open(file_name, "w", encoding="utf-8") as f:
            f.write("=" * 80 + "\n")
            f.write("SALES DATA EXPLORATORY DATA ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")

            # Dataset overview
            f.write("1. DATASET OVERVIEW\n")
            f.write("-" * 80 + "\n")
            f.write(f"Shape: {df.shape}\n")
            f.write(f"Columns: {df.columns.tolist()}\n\n")

            f.write("Data Types:\n")
            f.write(str(df.dtypes) + "\n\n")

            f.write("Missing Values:\n")
            f.write(str(df.isnull().sum()) + "\n\n")

            # Descriptive stats
            f.write("2. DESCRIPTIVE STATISTICS\n")
            f.write("-" * 80 + "\n")
            f.write(str(df.describe(include='all')) + "\n\n")

            # Key metrics
            total_revenue = df["Revenue"].sum()
            total_orders = df["OrderID"].nunique()
            total_products = df["Product"].nunique()
            total_cities = df["City"].nunique()
            avg_order_value = total_revenue / total_orders if total_orders else 0

            f.write("3. KEY METRICS\n")
            f.write("-" * 80 + "\n")
            f.write(f"Total Revenue: {total_revenue:,.2f}\n")
            f.write(f"Total Orders: {total_orders}\n")
            f.write(f"Unique Products: {total_products}\n")
            f.write(f"Cities Covered: {total_cities}\n")
            f.write(f"Average Order Value: {avg_order_value:,.2f}\n\n")

            # Insights
            f.write("4. REVENUE BY CATEGORY\n")
            f.write("-" * 80 + "\n")
            f.write(insights["revenue_by_category"].to_string(index=False) + "\n\n")

            f.write("5. REVENUE BY CITY\n")
            f.write("-" * 80 + "\n")
            f.write(insights["revenue_by_city"].to_string(index=False) + "\n\n")

            f.write("6. QUANTITY SOLD BY PRODUCT\n")
            f.write("-" * 80 + "\n")
            f.write(insights["quantity_by_product"].to_string(index=False) + "\n\n")

            f.write("7. TOP PRODUCTS BY REVENUE\n")
            f.write("-" * 80 + "\n")
            f.write(insights["top_products_by_revenue"].to_string(index=False) + "\n\n")

            f.write("8. MONTHLY REVENUE\n")
            f.write("-" * 80 + "\n")
            f.write(insights["monthly_revenue"].to_string(index=False) + "\n\n")

        print(f"EDA report saved successfully as '{file_name}'")
    except Exception as e:
        print(f"Error saving report: {e}")

# =========================================================
# MAIN FUNCTION
# =========================================================
def main():
    print("=" * 80)
    print("SALES DATA EXPLORATORY DATA ANALYSIS PROJECT")
    print("=" * 80)

    try:
        # Step 1: Load data
        df = load_data(FILE_NAME)

        # Step 2: Clean data
        df = clean_data(df)

        # Step 3: Show overview
        dataset_overview(df)

        # Step 4: Descriptive analysis
        descriptive_analysis(df)

        # Step 5: Business insights
        insights = business_insights(df)

        # Step 6: Save cleaned dataset
        save_cleaned_data(df)

        # Step 7: Save report
        save_report(df, insights)

        print("\n" + "=" * 80)
        print("EDA project completed successfully!")
        print(f"Files generated:")
        print(f"1. {FILE_NAME}  -> original dataset")
        print(f"2. {CLEANED_FILE} -> cleaned dataset")
        print(f"3. {REPORT_FILE} -> analysis report")
        print("=" * 80)

    except Exception as e:
        print(f"\nError: {e}")

# =========================================================
# RUN
# =========================================================
if __name__ == "__main__":
    main()