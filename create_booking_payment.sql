-- Stored Procedure: create_booking
CREATE OR REPLACE PROCEDURE create_booking (
  p_user_id       IN NUMBER,
  p_venue_id      IN NUMBER,
  p_start         IN DATE,
  p_end           IN DATE,
  p_status        IN VARCHAR2 DEFAULT 'BOOKED',
  p_booking_id    OUT NUMBER
) AS
  v_hours NUMBER;
  v_rent_per_hour NUMBER(12,2);
  v_total NUMBER(12,2);
BEGIN
  -- fetch rent
  SELECT rent_per_hour INTO v_rent_per_hour FROM venues WHERE venue_id = p_venue_id;

  -- calculate hours (allow fractional hours); Oracle DATE arithmetic: (end - start)*24 gives hours
  v_hours := (p_end - p_start) * 24;

  IF v_hours <= 0 THEN
    RAISE_APPLICATION_ERROR(-20002, 'Invalid duration: booking end must be after start.');
  END IF;

  v_total := ROUND(v_hours * v_rent_per_hour, 2);

  -- insert booking
  p_booking_id := seq_bookings.NEXTVAL;
  INSERT INTO bookings(booking_id, user_id, venue_id, booking_start, booking_end, status, total_amount)
  VALUES (p_booking_id, p_user_id, p_venue_id, p_start, p_end, p_status, v_total);

  COMMIT;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20003, 'Venue not found.');
  WHEN OTHERS THEN
    ROLLBACK;
    RAISE;
END;
/
