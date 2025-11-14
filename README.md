# A-SDLC Exercise - Ecommerce Data Pipeline

**Student:** Mohit R (SRN: R22EK044) • Reva University • mohit.radkrishnan@gmail.com • +91 9019776340

## Context

This project was completed as part of a **guest lecture on Agentic SDLC (A-SDLC)** conducted by the **Diligent team**. The exercise demonstrates the use of Cursor IDE for developing a complete data pipeline using AI-assisted development.

## Exercise Overview

**Duration:** 30 minutes

**Tool:** Develop with Cursor (A-SDLC)

### Task Requirements

1. ✅ Use a GitHub account to push this code
2. ✅ Write a prompt to generate synthetic ecommerce data (around 5 files)
3. ✅ Write a prompt to ingest the data into a database (SQLite)
4. ✅ Write a prompt to generate a SQL query that joins multiple tables and generates an output

## Prompts Used

### 1. Prompt for Generating Synthetic Ecommerce Data

```
Create 5 CSV files with synthetic ecommerce data for an online store, u can use the below example for generating
Example 5 csv file :
1. products.csv - 100+ products 
2. customers.csv - 200+ customers 
3. orders.csv - 500+ orders 
4. order_items.csv - 1000+ order items 
5. payments.csv - payment records

Requirements:
1.CSV format with headers
2. Maintain referential integrity between files
3. Realistic data with proper relationships
4. Include edge cases (like low stock, cancelled orders, failed payments etc)
5. Dates should be in yyyy-mm-dd formate since sqlite can parse it easily
6. Price Amount to be in INR 
7. Use Indian Names for customers and indian cities for locations
6. Save all 5 files in the data directory
```

### 2. Prompt for Ingesting Data into SQLite Database

```
Now since the data is generated, create a python script to ingest all the 5 csv files from @data into a SQLite Databse
1.create a Databse file in the database directory 
2. create appropriate schema  with the tables for each csv file and make sure the realtionship between them work like indended 
3. insert all the datas into their respective tables 
4.handle any missing or null values appriotely 
5. also show progress for how many datas has been inserted in the database
```

### 3. Prompt for Generating SQL Query with Joins

```
Generate 5 SQL Queries which might be used in Real Life to Analyze the Data in the Database and store it in sql file
Give queries with joining multiple tables
Make sure each query gives approriate and meaningful output for a person to analyze the database
Mention why that query is used in comment line and also create a python script to run those sql commands and show the output 
```

## Conversation History

The complete prompting chat with Cursor IDE, including all prompts, responses, and actions performed, is documented in the [`chat_cursor.md`](chat_cursor.md) file and can be viewed if required to see the actions done.


