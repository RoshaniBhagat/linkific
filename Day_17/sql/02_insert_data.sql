INSERT INTO Products(ProductName,Category,Price)
VALUES
('Laptop','Electronics',60000),
('Mouse','Accessories',700),
('Keyboard','Accessories',1500),
('Monitor','Electronics',18000),
('Tablet','Electronics',25000);

INSERT INTO Customers(CustomerName,City)
VALUES
('Ravi','Bangalore'),
('Sneha','Mangalore'),
('Amit','Delhi'),
('Priya','Mumbai'),
('Rahul','Pune');

INSERT INTO Sales(CustomerID,ProductID,Quantity,SaleDate)
VALUES
(1,1,1,'2024-01-15'),
(2,2,5,'2024-02-10'),
(3,3,2,'2024-03-12'),
(4,4,1,'2024-04-18'),
(5,5,3,'2024-05-21'),
(1,3,2,'2025-01-10'),
(2,1,1,'2025-02-15'),
(3,5,2,'2025-03-25');