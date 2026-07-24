
--SQL Project: Music Store Data Analysis
SELECT * 
FROM employee 
ORDER BY levels DESC 
LIMIT 1;

SELECT billing_country, COUNT(*) AS total_invoices 
FROM invoice 
GROUP BY billing_country 
ORDER BY total_invoices DESC;

SELECT total 
FROM invoice 
ORDER BY total DESC 
LIMIT 3;

SELECT billing_city, SUM(total) AS total_revenue 
FROM invoice 
GROUP BY billing_city 
ORDER BY total_revenue DESC 
LIMIT 1;

SELECT c.customer_id, c.first_name, c.last_name, SUM(i.total) AS total_spent
FROM customer c
JOIN invoice i ON c.customer_id = i.customer_id
GROUP BY c.customer_id
ORDER BY total_spent DESC
LIMIT 1;

SELECT DISTINCT c.email, c.first_name, c.last_name
FROM customer c
JOIN invoice i ON c.customer_id = i.customer_id
JOIN invoice_line il ON i.invoice_id = il.invoice_id
JOIN track t ON il.track_id = t.track_id
JOIN genre g ON t.genre_id = g.genre_id
WHERE g.name = 'Rock'
ORDER BY c.email ASC;

SELECT ar.artist_id, ar.name, COUNT(t.track_id) AS total_track_count
FROM artist ar
JOIN album al ON ar.artist_id = al.artist_id
JOIN track t ON al.album_id = t.album_id
JOIN genre g ON t.genre_id = g.genre_id
WHERE g.name = 'Rock'
GROUP BY ar.artist_id
ORDER BY total_track_count DESC
LIMIT 10;

SELECT name, milliseconds 
FROM track 
WHERE milliseconds > (
    SELECT AVG(milliseconds) 
    FROM track
)
ORDER BY milliseconds DESC;

WITH top_artist AS (
    SELECT ar.artist_id, ar.name AS artist_name, 
           SUM(il.unit_price * il.quantity) AS total_sales
    FROM invoice_line il
    JOIN track t ON il.track_id = t.track_id
    JOIN album al ON t.album_id = al.album_id
    JOIN artist ar ON al.artist_id = ar.artist_id
    GROUP BY ar.artist_id
    ORDER BY total_sales DESC
    LIMIT 1
)
SELECT c.customer_id, c.first_name, c.last_name, ta.artist_name, 
       SUM(il.unit_price * il.quantity) AS amount_spent
FROM invoice i
JOIN customer c ON i.customer_id = c.customer_id
JOIN invoice_line il ON i.invoice_id = il.invoice_id
JOIN track t ON il.track_id = t.track_id
JOIN album al ON t.album_id = al.album_id
JOIN top_artist ta ON al.artist_id = ta.artist_id
GROUP BY c.customer_id, ta.artist_name
ORDER BY amount_spent DESC;

WITH popular_genre AS (
    SELECT COUNT(il.quantity) AS purchases, c.country, g.name, g.genre_id,
           ROW_NUMBER() OVER(PARTITION BY c.country ORDER BY COUNT(il.quantity) DESC) AS RowNo
    FROM invoice_line il
    JOIN invoice i ON i.invoice_id = il.invoice_id
    JOIN customer c ON c.customer_id = i.customer_id
    JOIN track t ON t.track_id = il.track_id
    JOIN genre g ON g.genre_id = t.genre_id
    GROUP BY c.country, g.name, g.genre_id
)
SELECT country, name AS genre_name, purchases
FROM popular_genre 
WHERE RowNo = 1;

WITH customer_spending_per_country AS (
    SELECT c.customer_id, c.first_name, c.last_name, i.billing_country, 
           SUM(i.total) AS total_spending,
           ROW_NUMBER() OVER(PARTITION BY i.billing_country ORDER BY SUM(i.total) DESC) AS RowNo
    FROM customer c
    JOIN invoice i ON c.customer_id = i.customer_id
    GROUP BY c.customer_id, i.billing_country
)
SELECT customer_id, first_name, last_name, billing_country, total_spending
FROM customer_spending_per_country
WHERE RowNo = 1
ORDER BY billing_country ASC;