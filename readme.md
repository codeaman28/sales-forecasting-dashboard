# 📊 Walmart Sales Data Analysis

## 📌 Project Overview

This project focuses on analyzing Walmart sales data to identify trends, patterns, and key business insights. Using Python, we perform data cleaning, exploratory data analysis (EDA), and visualization to understand how different factors like holidays, temperature, and economic indicators affect sales.

---

## 🎯 Objectives

- Understand sales trends over time
- Analyze store performance
- Study the impact of holidays on sales
- Explore relationships between sales and external factors (temperature, unemployment, fuel price)
- Generate actionable business insights

---

## 🛠️ Tools & Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib

---

## 📂 Dataset

- Dataset: Walmart Sales Dataset
- Features include: Store, Date, Weekly Sales, Holiday Flag, Temperature, Fuel Price, CPI, Unemployment

---

## 🧹 Data Cleaning Steps

- Removed extra spaces from column names
- Converted `Date` column to datetime format
- Handled inconsistent date formats using `dayfirst=True`
- Removed duplicate records
- Checked for missing values

---

## 📊 Exploratory Data Analysis (EDA)

### 1. Sales Trend Analysis

- Analyzed how sales change over time
- Identified peak sales periods

### 2. Store Performance

- Compared total sales across different stores
- Identified top-performing stores

### 3. Holiday Impact

- Compared sales during holiday vs non-holiday weeks

### 4. External Factors Analysis

- Studied impact of:
  - Temperature
  - Unemployment
  - Fuel Price

- Used scatter plots to identify relationships

### 5. Correlation Analysis

- Measured relationships between variables using correlation matrix

---

## 📈 Key Insights

- Sales fluctuate over time with noticeable peak periods
- Certain stores consistently generate higher revenue
- Sales tend to increase during holiday periods
- External factors like unemployment and temperature show some correlation with sales
- Economic indicators can influence overall sales performance

---

## 💡 Business Recommendations

- Increase inventory and marketing during high-demand periods
- Focus on improving performance of low-performing stores
- Plan promotional strategies around holidays
- Monitor economic indicators to forecast sales trends

---

## 📁 Project Structure

```
Walmart-Sales-Analysis/
│
├── analysis.ipynb
├── Walmart_Sales.csv
├── README.md
```

---

## 🚀 Conclusion

This project demonstrates how data analysis can be used to extract meaningful insights from raw data. It highlights the importance of data-driven decision-making in improving business performance.

---

## 👨‍💻 Author

Aman Singh
