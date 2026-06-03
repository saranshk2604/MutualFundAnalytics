# Mutual Fund Analytics Platform

## Project Overview

This project focuses on data ingestion, validation, and exploratory analysis of mutual fund datasets. The objective is to build a foundation for a comprehensive mutual fund analytics platform by integrating historical fund data, performance metrics, investor transactions, portfolio holdings, and live NAV information.

## Technologies Used

* Python
* Pandas
* NumPy
* Requests
* Git & GitHub

## Project Structure

```text
MutualFundAnalytics
│
├── data
│   ├── raw
│   └── processed
│
├── reports
├── notebooks
├── dashboard
├── sql
│
├── data_ingestion.py
├── validate_amfi_codes.py
├── explore_fund_master.py
├── live_nav_fetch.py
├── requirements.txt
└── README.md
```

## Day 1 Deliverables

* Loaded and validated 10 datasets.
* Performed data quality assessment.
* Conducted exploratory analysis on fund master data.
* Validated AMFI codes across datasets.
* Integrated MFAPI for live NAV retrieval.
* Generated data quality reports.

## Key Findings

* No duplicate records detected.
* Only 12 business-justified missing values found.
* All 40 AMFI codes successfully validated.
* Live NAV data successfully retrieved through MFAPI.

## Status

Day 1 completed successfully.
