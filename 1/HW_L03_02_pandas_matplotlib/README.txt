================================================================================
PANDAS DATA ANALYSIS - CUSTOMER ORDERS PROJECT
================================================================================

A data analysis project using Pandas to load and explore customer, order, 
and product datasets.

================================================================================
TECHNOLOGIES
================================================================================

- Python 3.x
- Pandas

================================================================================
FILES
================================================================================

1) 1.ipynb - Jupyter Notebook

   Jupyter notebook for interactive data analysis.

   Sample code:
   customers = pandas.read_csv('import/customers.csv')
   orders = pandas.read_csv('import/orders.csv')
   product = pandas.read_csv('import/product.csv')
   print(customers.head())


2) 1.py - Python Script

   Python script version of the analysis.

   Sample code:
   customers = pandas.read_csv('import/customers.csv')
   print(customers.head())

================================================================================
HOW TO RUN
================================================================================

pip install pandas

python 1.py

# Or open 1.ipynb in Jupyter:
jupyter notebook 1.ipynb

================================================================================
NOTES
================================================================================

- This project requires CSV files in the 'import' folder:
  - customers.csv
  - orders.csv
  - product.csv

- The notebook currently shows an error because 'import/product.csv' 
  is missing. Make sure all required CSV files exist.

================================================================================
AUTHOR
================================================================================

Parham Quantum

================================================================================