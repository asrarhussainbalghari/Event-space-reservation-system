-- Daily bookings view
CREATE OR REPLACE VIEW vw_daily_bookings AS
SELECT
  TRUNC(b.booking_start) AS booking_date,
  v.venue_id,
  v.name AS venue_name,
  COUNT(*) AS bookings_count,
  SUM(b.total_amount) AS total_amount
FROM bookings b
JOIN venues v ON v.venue_id = b.venue_id
GROUP BY TRUNC(b.booking_start), v.venue_id, v.name;

-- Monthly revenue by venue
CREATE OR REPLACE VIEW vw_monthly_revenue AS
SELECT
  TO_CHAR(b.booking_start, 'YYYY-MM') AS year_month,
  v.venue_id,
  v.name AS venue_name,
  SUM(b.total_amount) AS revenue
FROM bookings b
JOIN venues v ON v.venue_id = b.venue_id
WHERE b.status != 'CANCELLED'
GROUP BY TO_CHAR(b.booking_start, 'YYYY-MM'), v.venue_id, v.name;

-- Upcoming bookings (next X days can be parameterized in client)
CREATE OR REPLACE VIEW vw_upcoming_bookings AS
SELECT b.booking_id, u.name as user_name, v.name as venue_name, b.booking_start, b.booking_end, b.status
FROM bookings b
JOIN users u ON u.user_id = b.user_id
JOIN venues v ON v.venue_id = b.venue_id
WHERE b.booking_end >= TRUNC(SYSDATE)
ORDER BY b.booking_start;
