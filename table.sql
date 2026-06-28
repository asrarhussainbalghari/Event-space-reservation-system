-- 1. Sequences (Oracle 10g)
CREATE SEQUENCE seq_venues START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE seq_users  START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE seq_bookings START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE seq_payments START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;

-- 2. VENUES
CREATE TABLE venues (
  venue_id      NUMBER PRIMARY KEY,
  name          VARCHAR2(200) NOT NULL,
  location      VARCHAR2(300),
  capacity      NUMBER,
  rent_per_hour NUMBER(12,2) DEFAULT 0
);

-- 3. USERS
CREATE TABLE users (
  user_id   NUMBER PRIMARY KEY,
  name      VARCHAR2(200) NOT NULL,
  email     VARCHAR2(200) UNIQUE,
  phone     VARCHAR2(50),
  user_type VARCHAR2(20) DEFAULT 'CUSTOMER' 
);

-- 4. BOOKINGS
CREATE TABLE bookings (
  booking_id    NUMBER PRIMARY KEY,
  user_id       NUMBER NOT NULL,
  venue_id      NUMBER NOT NULL,
  booking_start DATE NOT NULL, 
  booking_end   DATE NOT NULL,
  status        VARCHAR2(20) DEFAULT 'BOOKED', 
  total_amount  NUMBER(12,2) DEFAULT 0,
  created_at    DATE DEFAULT SYSDATE,
  CONSTRAINT fk_bookings_user FOREIGN KEY (user_id) REFERENCES users(user_id),
  CONSTRAINT fk_bookings_venue FOREIGN KEY (venue_id) REFERENCES venues(venue_id),
  CONSTRAINT chk_booking_times CHECK (booking_end > booking_start)
);

-- 5. PAYMENTS
CREATE TABLE payments (
  payment_id   NUMBER PRIMARY KEY,
  booking_id   NUMBER UNIQUE, 
  amount       NUMBER(12,2) NOT NULL,
  payment_date DATE DEFAULT SYSDATE,
  method       VARCHAR2(50),
  receipt_no   VARCHAR2(100),
  CONSTRAINT fk_payments_booking FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
);
