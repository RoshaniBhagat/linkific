-- Total Sales

SELECT
SUM(s.Quantity*p.Price) AS TotalSales
FROM Sales s
JOIN Products p
ON s.ProductID=p.ProductID;


-- Sales by Category

SELECT
Category,
SUM(Quantity*Price) AS Revenue
FROM Sales s
JOIN Products p
ON s.ProductID=p.ProductID
GROUP BY Category;


-- Sales by Customer

SELECT
CustomerName,
SUM(Quantity*Price) Revenue
FROM Sales s
JOIN Customers c
ON s.CustomerID=c.CustomerID
JOIN Products p
ON s.ProductID=p.ProductID
GROUP BY CustomerName;


-- Monthly Sales

SELECT
DATE_TRUNC('month',SaleDate) Month,
SUM(Quantity*Price) Revenue
FROM Sales s
JOIN Products p
ON s.ProductID=p.ProductID
GROUP BY Month
ORDER BY Month;