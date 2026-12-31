-- 1. Annual sales and growth
SELECT year, SUM(units_sold) AS units FROM ev_sales GROUP BY year ORDER BY year;

-- 2. Sales by vehicle category
SELECT category, SUM(units_sold) AS units FROM ev_sales GROUP BY category ORDER BY units DESC;

-- 3. Manufacturer market share (%)
SELECT manufacturer,
       ROUND(100.0 * SUM(units_sold) / (SELECT SUM(units_sold) FROM ev_sales), 2) AS share_pct
FROM ev_sales GROUP BY manufacturer ORDER BY share_pct DESC;

-- 4. Battery technology adoption by year
SELECT year, battery_type, SUM(units_sold) AS units
FROM ev_sales GROUP BY year, battery_type ORDER BY year, units DESC;

-- 5. Average driving range by category
SELECT category, ROUND(AVG(range_km)) AS avg_range_km FROM ev_sales GROUP BY category;

-- 6. Customer rating by category
SELECT category, ROUND(AVG(customer_rating), 2) AS avg_rating FROM ev_sales GROUP BY category;

-- 7. Manufacturing country distribution
SELECT country, SUM(units_sold) AS units FROM ev_sales GROUP BY country ORDER BY units DESC;
