-- Stored Procedure: process_payment
CREATE OR REPLACE PROCEDURE process_payment (
  p_booking_id IN NUMBER,
  p_amount     IN NUMBER,
  p_method     IN VARCHAR2,
  p_receipt_no IN VARCHAR2,
  p_payment_id OUT NUMBER
) AS
  v_existing NUMBER;
BEGIN
  SELECT COUNT(*) INTO v_existing FROM bookings WHERE booking_id = p_booking_id;

  IF v_existing = 0 THEN
    RAISE_APPLICATION_ERROR(-20004, 'Booking not found for payment.');
  END IF;

  p_payment_id := seq_payments.NEXTVAL;

  INSERT INTO payments(payment_id, booking_id, amount, payment_date, method, receipt_no)
  VALUES (p_payment_id, p_booking_id, p_amount, SYSDATE, p_method, p_receipt_no);

  -- Optionally mark booking as CONFIRMED if payment successful
  UPDATE bookings SET status = 'CONFIRMED' WHERE booking_id = p_booking_id;

  COMMIT;
EXCEPTION
  WHEN OTHERS THEN
    ROLLBACK;
    RAISE;
END;
/
