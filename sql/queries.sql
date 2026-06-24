# Revenue By Category 
SELECT
  category,
  SUM(final_price) AS revenue
FROM orders
GROUP BY category
ORDER BY revenue DESC;
#Revenue By  Location
SELECT
  location,
  SUM(final_price) AS revenue
FROM orders
GROUP BY location
ORDER BY revenue DESC;
#Revenue by category within Delhi
SELECT
  category,
  SUM(final_price) AS revenue
FROM orders
WHERE location = 'Delhi'
GROUP BY category
ORDER BY revenue DESC;
# Revenue by payment_method and device
SELECT
  payment_method,
  device,
  SUM(final_price) AS revenue
FROM orders
GROUP BY payment_method, device
ORDER BY revenue DESC;
