CREATE TABLE customers (
    customerid VARCHAR(10) PRIMARY KEY,
    customername VARCHAR(100),
    city VARCHAR(50),
    state VARCHAR(50)
);

CREATE TABLE products (
    productid VARCHAR(10) PRIMARY KEY,
    productname VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2)
);

CREATE TABLE sales (
    orderid INT PRIMARY KEY,
    orderdate DATE,
    customerid VARCHAR(10),
    productid VARCHAR(10),
    quantity INT,
    FOREIGN KEY (customerid) REFERENCES customers(customerid),
    FOREIGN KEY (productid) REFERENCES products(productid)
);

CREATE TABLE employees (
    employeeid INT PRIMARY KEY,
    employeename VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2)
);