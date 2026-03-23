SHOW TABLES;

DESCRIBE Nike_sales_performance;

SELECT * 
FROM Nike_sales_performance
LIMIT 10;

SELECT SUM(Revenue) AS Total_Revenue
FROM Nike_sales_performance;

SELECT SUM(Profit) AS Total_Profit
FROM Nike_sales_performance;

SELECT SUM(Units_Sold) AS Total_Units_Sold
FROM Nike_sales_performance;

SELECT Region, SUM(Revenue) AS Total_Revenue
FROM Nike_sales_performance
GROUP BY Region
ORDER BY Total_Revenue DESC;

SELECT Product_Line, SUM(Units_Sold) AS Total_Sales
FROM Nike_sales_performance
GROUP BY Product_Line
ORDER BY Total_Sales DESC;

SELECT Sales_Channel, SUM(Revenue) AS Channel_Revenue
FROM Nike_sales_performance
GROUP BY Sales_Channel
ORDER BY Channel_Revenue DESC;

SELECT Gender_Category, SUM(Units_Sold) AS Units_Sold
FROM Nike_sales_performance
GROUP BY Gender_Category;

SELECT Product_Name, SUM(Revenue) AS Total_Revenue
FROM Nike_sales_performance
GROUP BY Product_Name
ORDER BY Total_Revenue DESC
LIMIT 5;

SELECT MONTH(Order_Date) AS Month, SUM(Revenue) AS Monthly_Revenue
FROM Nike_sales_performance
GROUP BY MONTH(Order_Date)
ORDER BY Month;

SELECT AVG(Discount_Applied) AS Avg_Discount
FROM Nike_sales_performance;

SELECT Region, SUM(Profit) AS Total_Profit
FROM Nike_sales_performance
GROUP BY Region
ORDER BY Total_Profit DESC;

SELECT Order_ID, Product_Name, Revenue
FROM Nike_sales_performance
ORDER BY Revenue DESC
LIMIT 10;