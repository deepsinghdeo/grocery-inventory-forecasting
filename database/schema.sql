-- Create database
CREATE DATABASE IF NOT EXISTS grocery_inventory_db;
USE grocery_inventory_db;

-- Products table
CREATE TABLE IF NOT EXISTS products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50)
);

-- Sales table (cleaned sales data)
CREATE TABLE IF NOT EXISTS sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    sale_date DATE NOT NULL,
    product_id INT NOT NULL,
    units_sold INT NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- Inventory table
CREATE TABLE IF NOT EXISTS inventory (
    product_id INT PRIMARY KEY,
    stock_available INT NOT NULL,
    reorder_level INT NOT NULL,
    last_updated DATE,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- Forecast table (ML output)
CREATE TABLE IF NOT EXISTS inventory_prediction (
    forecast_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    forecast_date DATE NOT NULL,
    predicted_units INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
    
    CREATE TABLE raw_sales_data (
    product_id VARCHAR(20),
    product_name VARCHAR(100),
    category VARCHAR(50),
    supplier_id VARCHAR(20),
    supplier_name VARCHAR(100),
    stock_quantity INT,
    reorder_level INT,
    reorder_quantity INT,
    unit_price DECIMAL(10,2),
    sales_volume INT,
    inventory_turnover_rate INT,
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE suppliers (
    supplier_id VARCHAR(20) PRIMARY KEY,
    supplier_name VARCHAR(100) NOT NULL,
    contact_email VARCHAR(100),
    contact_phone VARCHAR(15),
    address VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE categories (
    category_id INT PRIMARY KEY AUTO_INCREMENT,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    description VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
