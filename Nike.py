import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("/Users/darshanvindur/Downloads/Nike_Sales_Uncleaned.csv")

print(df.head())
print(df.columns.tolist())
print(df.info())

# Clean column names
df.columns = df.columns.str.strip().str.replace(" ", "").str.replace("_", "")

# Rename columns
df.rename(columns={
    "OrderID": "CustomerID",
    "InvoiceNo": "CustomerID",
    "Date": "InvoiceDate",
    "OrderDate": "InvoiceDate",
    "Price": "UnitPrice",
    "Sales": "TotalAmount",
    "Revenue": "TotalAmount",
    "Qty": "Quantity"
}, inplace=True)

print(df.columns.tolist())

# Remove missing customer IDs
df = df.dropna(subset=["CustomerID"])

# Convert date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], dayfirst=True, errors="coerce")

# Create TotalAmount if not present
if "TotalAmount" not in df.columns:
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

# Remove missing dates
df = df.dropna(subset=["InvoiceDate"])

# Snapshot date
snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)
print("Snapshot date:", snapshot_date)

# RFM calculation
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "CustomerID": "count",
    "TotalAmount": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print(rfm.head())

# Remove customers with zero monetary
rfm = rfm[rfm["Monetary"] > 0]

# Quantile scoring
def quantile_score(series, reverse=False):
    bins = pd.qcut(series.rank(method="first"), q=5, duplicates="drop")
    labels = range(1, len(bins.cat.categories) + 1)

    if reverse:
        labels = list(reversed(labels))

    return pd.qcut(series.rank(method="first"),
                   q=len(labels),
                   labels=labels)

# Apply scoring
rfm["R_Score"] = quantile_score(rfm["Recency"], reverse=True)
rfm["F_Score"] = quantile_score(rfm["Frequency"])
rfm["M_Score"] = quantile_score(rfm["Monetary"])

# Combine RFM score
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

# Segment customers
def segment(row):
    score = row["RFM_Score"]
    if score >= "555":
        return "Champions"
    elif score >= "445":
        return "Loyal Customers"
    elif score >= "334":
        return "Potential Loyalists"
    else:
        return "At Risk"

rfm["Segment"] = rfm.apply(segment, axis=1)

print(rfm["Segment"].value_counts())

# Save results
rfm.to_csv("/Users/darshanvindur/Downloads/Nike_RFM_Segmentation.csv")

print(rfm.describe())

print(rfm.groupby("Segment")[["Recency","Frequency","Monetary"]].mean())

# ===============================
# VISUALIZATIONS
# ===============================

sns.set_style("whitegrid")

# 1 Recency Distribution
plt.figure()
plt.hist(rfm["Recency"], bins=30)
plt.title("Recency Distribution")
plt.xlabel("Recency (Days)")
plt.ylabel("Customers")
plt.show()

# 2 Frequency Distribution
plt.figure()
plt.hist(rfm["Frequency"], bins=30)
plt.title("Frequency Distribution")
plt.xlabel("Number of Purchases")
plt.ylabel("Customers")
plt.show()

# 3 Monetary Distribution
plt.figure()
plt.hist(rfm["Monetary"], bins=30)
plt.title("Monetary Value Distribution")
plt.xlabel("Total Spending")
plt.ylabel("Customers")
plt.show()

# 4 Customer Segment Count
plt.figure()
rfm["Segment"].value_counts().plot(kind="bar")
plt.title("Customer Segments Count")
plt.xlabel("Segment")
plt.ylabel("Number of Customers")
plt.show()

# 5 Revenue Contribution by Segment
plt.figure()
segment_revenue = rfm.groupby("Segment")["Monetary"].sum().sort_values(ascending=False)
segment_revenue.plot(kind="bar")
plt.title("Revenue Contribution by Customer Segment")
plt.xlabel("Segment")
plt.ylabel("Revenue")
plt.show()

# 6 Pie Chart of Customer Segments
plt.figure()
rfm["Segment"].value_counts().plot(kind="pie", autopct='%1.1f%%')
plt.title("Customer Segment Distribution")
plt.ylabel("")
plt.show()

# 7 Correlation Heatmap
plt.figure()
corr = rfm[["Recency","Frequency","Monetary"]].corr()
sns.heatmap(corr, annot=True)
plt.title("RFM Correlation Heatmap")
plt.show()

print("Project completed successfully")