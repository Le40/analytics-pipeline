# Olist E-commerce Analytics – Power BI

An end-to-end analytics solution based on the Brazilian Olist e-commerce dataset, implemented entirely in Power BI.

This project is an alternative to the Python and SQL implementation available in this repository, with all data transformations performed in Power Query.

## Overview

- Data ingestion, cleaning and transformation using Power Query (M)
- Dimensional data modelling
- Reusable transformation functions
- DAX measures and interactive reports

## Reports

- Sales Overview
![Sales Overview](screenshots/pbi-sales.png)
- Shipping & Delivery
![Shipping & Delivery](screenshots/pbi-delivery.png)
- Customer Satisfaction
![Customer Satisfaction](screenshots/pbi-reviews.png)

## Dataset

The raw Olist CSV files are shared between both implementations and stored in the repository's data folder.

Original dataset: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## Getting Started

1. Open the `.pbip` project in Power BI Desktop.
2. Open Power Query and update the `DataFolder` parameter to point to the folder containing the raw CSV files.
3. Apply the changes and refresh the model.
