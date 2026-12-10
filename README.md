# 🌾 Krishi-Vision Node: Agritech Data Analytics & Offline Remedy Engine

An end-to-end Data Analytics and ETL pipeline built using **Python, SQL (SQLite), Pandas, NumPy, and Matplotlib**. This project processes 54,305 agricultural records across 38 crop categories to analyze disease distributions and provide sub-millisecond offline treatment lookups.

## 🚀 Project Architecture & Workflow
1. **Automated Data Ingestion (ETL):** Used Python (`os` & `Pandas`) to scan nested directories and structure 54,305 raw files into a clean analytical ledger.
2. **Data Standardization:** Applied **NumPy** arrays and `PIL` to resize and normalize pixel matrices `(224x224x3)` for uniform data processing.
3. **Exploratory Data Analysis (EDA):** Visualized crop distributions, healthy-to-diseased ratios, and top recurring plant infections using **Matplotlib**.
4. **Offline Relational Database (SQLite):** Designed a lightweight RDBMS (`krishi_vision.db`) mapped with certified multi-lingual (Hindi, Hinglish, English) remedies for zero-internet, low-latency retrieval.

## 📊 Exploratory Data Analysis (EDA)

### 1. Crop Category Distribution
![Crop Distribution](crop_distribution.png)

### 2. Healthy vs. Diseased Ratio
![Health Status](health_status_pie.png)

### 3. Top 10 Most Frequent Crop Diseases
![Top 10 Diseases](top_10_diseases.png)

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Data Manipulation:** Pandas, NumPy
* **Database:** SQLite3 (SQL)
* **Visualization:** Matplotlib
