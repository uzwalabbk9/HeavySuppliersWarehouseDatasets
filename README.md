HeavySuppliers Warehouse Dataset
Overview
HeavySuppliers Warehouse Dataset is end to end project built using Python, Pandas, NumPy and Power BI.

The project provides business visibility across:

Inventory Performance
Warehouse Operations
Supplier Performance
Customer Analytics
Risk & Control Analytics
The solution transforms operational data into actionable insights through automated analytics pipelines and interactive Power BI dashboards.

Business Problem
Supply chain teams often struggle with fragmented reporting across inventory, warehouses, suppliers and customers.

This project consolidates operational data into a unified analytics platform that helps decision-makers:

Monitor inventory health
Evaluate warehouse performance
Assess supplier reliability
Understand customer behaviour
Identify business risks
Project Architecture
Data Sources ↓ Data Preparation & Validation ↓ Analytics Processing ↓ Business KPIs ↓ Power BI Dashboards ↓ Executive Decision Support

Data Quality Check
Run `python scripts/check_inventory_quality.py` from the repository root before preparing inventory data. The check validates required columns, location keys, numeric stock values, and stock capacity; it exits with an error when it finds invalid rows.
The current raw inventory data has 180 rows where `current_stock` exceeds `max_stock`, so the check reports this issue until the source data is corrected.

Analytics Modules
Inventory Analytics
Product Performance Analysis
Fast & Slow Moving Products
Inventory Turnover
Stock Health
Inventory Ageing
ABC Classification
Overstock & Understock Analysis
Warehouse Analytics
Warehouse Utilisation
Throughput Analysis
Capacity Analysis
Warehouse Benchmark Ranking
Available Capacity Analysis
Supplier Analytics
Supplier Contribution Analysis
Reliability Analysis
Lead Time Analysis
Critical Supplier Identification
Supplier Dependency Analysis
Supplier Diversification Analysis
Customer Analytics
Customer Segmentation
Customer Lifetime Value
Customer Credit Risk
Customer Churn Analysis
Customer Retention Analysis
Risk Analytics
Supplier Risk Monitoring
Warehouse Risk Assessment
Customer Risk Assessment
Operational Risk Evaluation
Power BI Dashboards
Inventory Health Dashboard
Tracks inventory value, stock health, product movement and inventory risks.

Warehouse Efficiency Dashboard
Monitors utilisation, throughput, capacity gaps and warehouse performance.

Supplier Performance Dashboard
Evaluates supplier reliability, dependency risks and supplier contribution.

Customer Analytics Dashboard
Provides customer segmentation, revenue analysis, credit risk and retention insights.

Risk & Control Dashboard
Consolidates supplier, warehouse and customer risk indicators.

Technologies Used
Python
Pandas
NumPy
Power BI
VS Code
CSV Data Processing
Key Business Insights
Warehouse capacity gaps were identified.
Critical suppliers were highlighted for risk monitoring.
Customer churn risks were detected.
High-value customers were segmented.
Supplier dependency risks were assessed.
Future Improvements
Demand Forecasting
Inventory Forecasting
Reorder Point Optimisation
Safety Stock Calculation
Advanced Predictive Analytics
Author
Uzwala D
