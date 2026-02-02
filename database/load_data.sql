USE grocery_inventory_db;

LOAD DATA LOCAL INFILE 'C:/Users/deep/Downloads/idfcf/grocery-inventory-forecasting/data/processed/cleaned_sales_data.csv'
INTO TABLE sales
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(sale_date, product_id, units_sold);
