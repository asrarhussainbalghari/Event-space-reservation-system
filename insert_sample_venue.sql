-- Payment for Booking 1
INSERT INTO payments (payment_id, booking_id, amount, payment_date, method)
VALUES (1, 1, 8000, DATE '2025-12-09', 'cash');

-- Payment for Booking 2
INSERT INTO payments (payment_id, booking_id, amount, payment_date, method)
VALUES (2, 2, 1600, DATE '2025-12-09', 'online');
