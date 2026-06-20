# Sales Data EDA Analyzer

A one-file Python Exploratory Data Analysis (EDA) project that loads sales data, performs data cleaning, generates descriptive analysis, calculates revenue insights, and exports a cleaned dataset with an analysis report.

---

## Project Overview
This project is designed as a beginner-friendly **Data Analyst portfolio project**. It analyzes a sales dataset using Python and Pandas, then produces key business insights such as:

- Total revenue
- Revenue by category
- Revenue by city
- Quantity sold by product
- Top products by revenue
- Monthly revenue summary

The project also automatically:
- creates a sample dataset if no CSV file is found
- cleans the dataset
- saves a cleaned CSV file
- generates a text-based EDA report

---

## Features
- Loads sales data from CSV
- Automatically creates a sample dataset if the file is missing
- Removes duplicate rows
- Handles missing and invalid values
- Converts data types safely
- Creates a **Revenue** column
- Performs descriptive statistics
- Generates grouped business insights
- Saves cleaned dataset to CSV
- Exports a detailed EDA report to a text file

---

## Technologies Used
- **Python**
- **Pandas**
- **OS module**

---

## Project Structure
```bash
sales-data-eda-analyzer/
│── eda_project.py
│── sales_data.csv                # auto-created if missing
│── cleaned_sales_data.csv        # generated after running
│── eda_report.txt               # generated after running
│── README.md
