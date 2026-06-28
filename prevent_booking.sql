CREATE OR REPLACE TRIGGER trg_no_overlap_booking
BEFORE INSERT OR UPDATE ON bookings
FOR EACH ROW
DECLARE
  v_count NUMBER;
BEGIN
  -- If booking is CANCELLED we allow overlap (because canceled reservations shouldn't block)
  IF :NEW.status = 'CANCELLED' THEN
    RETURN;
  END IF;

  SELECT COUNT(*) INTO v_count
  FROM bookings b
  WHERE b.venue_id = :NEW.venue_id
    AND b.booking_id != NVL(:NEW.booking_id, -1) -- exclude self on update
    AND b.status != 'CANCELLED'
    -- Overlap condition: startA < endB AND endA > startB
    AND (:NEW.booking_start < b.booking_end AND :NEW.booking_end > b.booking_start);

  IF v_count > 0 THEN
    RAISE_APPLICATION_ERROR(-20001, 'Booking conflict: venue already booked for requested time.');
  END IF;
END;
/
