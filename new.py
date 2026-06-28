import streamlit as st
import cx_Oracle
from datetime import datetime

# -------------------------------
# DATABASE CONNECTION
# -------------------------------
DB_USER = "MYUSER"
DB_PASS = "mypass"
DB_DSN  = "127.0.0.1/XE"   # CHANGE IF USING XE

conn = cx_Oracle.connect(DB_USER, DB_PASS, DB_DSN)
cur = conn.cursor()

st.set_page_config(page_title="Event Reservation System", layout="wide")
st.title("🎪 Event Space Reservation System")

# -------------------------------
# SIDEBAR
# -------------------------------
menu = [
    "Home",
    "Manage Venues",
    "Manage Users",
    "Manage Bookings",
    "Manage Payments",
    "Reports"
]
choice = st.sidebar.selectbox("Menu", menu)

# -------------------------------
# HELPERS
# -------------------------------
def fetchall_dict(sql):
    cur.execute(sql)
    cols = [c[0] for c in cur.description]
    return [dict(zip(cols, row)) for row in cur.fetchall()]

def next_id(table, col):
    cur.execute(f"SELECT NVL(MAX({col}),0)+1 FROM {table}")
    return cur.fetchone()[0]

def delete_row(sql, params):
    try:
        cur.execute(sql, params)
        conn.commit()
        st.success("Deleted successfully")
    except cx_Oracle.DatabaseError as e:
        st.error(e)

# -------------------------------
# HOME
# -------------------------------
if choice == "Home":
    st.subheader("Welcome")
    st.write("""
    This system allows you to manage:
    - Venues
    - Users
    - Bookings
    - Payments
    - Reports
    """)

# -------------------------------
# VENUES
# -------------------------------
elif choice == "Manage Venues":
    st.subheader("🏢 Venues")

    with st.expander("➕ Add Venue"):
        name = st.text_input("Venue Name")
        location = st.text_input("Location")
        capacity = st.number_input("Capacity", min_value=1)
        rent = st.number_input("Rent per Hour", min_value=0)

        if st.button("Add Venue"):
            vid = next_id("venues", "venue_id")
            cur.execute("""
                INSERT INTO venues
                (venue_id, name, location, capacity, rent_per_hour)
                VALUES (:1,:2,:3,:4,:5)
            """, (vid, name, location, capacity, rent))
            conn.commit()
            st.success("Venue added successfully")
        
    st.write("### Existing Venues")
    st.table(fetchall_dict("SELECT * FROM venues ORDER BY venue_id"))
    st.write("### ❌ Delete Venue")
    venue_ids = fetchall_dict("SELECT venue_id FROM venues")
    if venue_ids:
        del_vid = st.selectbox("Select Venue ID", [v["VENUE_ID"] for v in venue_ids])
        if st.button("Delete Venue"):
            delete_row("DELETE FROM venues WHERE venue_id = :1", (del_vid,))

# -------------------------------
# USERS
# -------------------------------
elif choice == "Manage Users":
    st.subheader("👤 Users")

    with st.expander("➕ Add User"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        user_type = st.selectbox(
            "User Type", ["student","staff","faculty","admin","external"]
        )

        if st.button("Add User"):
            uid = next_id("users", "user_id")
            cur.execute("""
                INSERT INTO users
                (user_id, name, email, phone, user_type)
                VALUES (:1,:2,:3,:4,:5)
            """, (uid, name, email, phone, user_type))
            conn.commit()
            st.success("User added successfully")

    st.write("### Existing Users")
    st.table(fetchall_dict("SELECT * FROM users ORDER BY user_id"))
    st.write("### ❌ Delete User")
    user_ids = fetchall_dict("SELECT user_id FROM users")
    if user_ids:
        del_uid = st.selectbox("Select User ID", [u["USER_ID"] for u in user_ids])
        if st.button("Delete User"):
            delete_row("DELETE FROM users WHERE user_id = :1", (del_uid,))

# -------------------------------
# BOOKINGS
# -------------------------------
elif choice == "Manage Bookings":
    st.subheader("📅 Bookings")

    users = fetchall_dict("SELECT user_id, name FROM users")
    venues = fetchall_dict("SELECT venue_id, name, rent_per_hour FROM venues")

    with st.expander("➕ Create Booking"):
        user_id = st.selectbox("User", [u["USER_ID"] for u in users])

        venue_map = {
            v["VENUE_ID"]: v["RENT_PER_HOUR"] for v in venues
        }
        venue_id = st.selectbox("Venue", list(venue_map.keys()))

        start_d = st.date_input("Start Date")
        start_t = st.time_input("Start Time")
        end_d = st.date_input("End Date")
        end_t = st.time_input("End Time")

        start_dt = datetime.combine(start_d, start_t)
        end_dt = datetime.combine(end_d, end_t)

        duration_hours = (end_dt - start_dt).total_seconds() / 3600
        total_amount = max(0, duration_hours) * venue_map[venue_id]

        st.info(f"🧮 Calculated Amount: Rs {total_amount:.2f}")

        if st.button("Create Booking"):
            bid = next_id("bookings", "booking_id")
            cur.execute("""
                INSERT INTO bookings
                (booking_id, user_id, venue_id,
                 booking_start, booking_end,
                 status, total_amount, created_at)
                VALUES
                (:1,:2,:3,:4,:5,'BOOKED',:6,SYSDATE)
            """, (bid, user_id, venue_id, start_dt, end_dt, total_amount))
            conn.commit()
            st.success(f"Booking created (ID: {bid})")

    st.write("### Existing Bookings")
    st.table(fetchall_dict("SELECT * FROM bookings ORDER BY booking_id"))
    st.write("### ❌ Delete Booking")
    booking_ids = fetchall_dict("SELECT booking_id FROM bookings")
    if booking_ids:
        del_bid = st.selectbox("Select Booking ID", [b["BOOKING_ID"] for b in booking_ids])
        if st.button("Delete Booking"):
            try:
                # delete payments first
                cur.execute("DELETE FROM payments WHERE booking_id = :1", (del_bid,))
                cur.execute("DELETE FROM bookings WHERE booking_id = :1", (del_bid,))
                conn.commit()
                st.success("Booking and related payments deleted")
                st.experimental_rerun()
            except cx_Oracle.DatabaseError as e:
                st.error(e)

# -------------------------------
# PAYMENTS
# -------------------------------
elif choice == "Manage Payments":
    st.subheader("💳 Payments")

    # -----------------------------
    # ADD PAYMENT
    # -----------------------------
    with st.expander("➕ Process Payment"):

        booking_rows = fetchall_dict(
            "SELECT booking_id, total_amount FROM bookings ORDER BY booking_id"
        )

        if not booking_rows:
            st.warning("No bookings available.")
        else:
            booking_id = st.selectbox(
                "Booking ID",
                [b["BOOKING_ID"] for b in booking_rows]
            )

            amount = st.number_input(
                "Amount",
                min_value=0.0
            )

            method = st.selectbox(
                "Payment Method",
                ["cash", "online", "credit card", "bank transfer"]
            )

            receipt_no = st.text_input(
                "Receipt No (manual)",
                placeholder="e.g. RCPT-001"
            )

            if st.button("Process Payment"):
                try:
                    pid = next_id("payments", "payment_id")

                    cur.execute("""
                        INSERT INTO payments
                        (payment_id, booking_id, amount,
                         payment_date, method, receipt_no)
                        VALUES
                        (:1,:2,:3,SYSDATE,:4,:5)
                    """, (
                        pid,
                        booking_id,
                        amount,
                        method,
                        receipt_no
                    ))

                    conn.commit()
                    st.success("✅ Payment inserted successfully")

                except cx_Oracle.DatabaseError as e:
                    st.error(e)

    # -----------------------------
    # SHOW PAYMENTS
    # -----------------------------
    st.write("### Existing Payments")
    payments = fetchall_dict(
        "SELECT * FROM payments ORDER BY payment_id"
    )
    st.table(payments)

    # -----------------------------
    # DELETE PAYMENT
    # -----------------------------
    st.write("### ❌ Delete Payment")
    payment_ids = fetchall_dict("SELECT payment_id FROM payments")

    if payment_ids:
        del_pid = st.selectbox(
            "Select Payment ID",
            [p["PAYMENT_ID"] for p in payment_ids]
        )

        if st.button("Delete Payment"):
            delete_row(
                "DELETE FROM payments WHERE payment_id = :1",
                (del_pid,)
            )


# -------------------------------
# REPORTS
# -------------------------------
elif choice == "Reports":
    st.subheader("📊 Reports")

    # -------------------
    # BOOKING SUMMARY
    # -------------------
    st.write("### 📅 Booking Summary")
    st.table(fetchall_dict("""
        SELECT status, COUNT(*) AS total_bookings
        FROM bookings
        GROUP BY status
    """))

    # -------------------
    # PAYMENT SUMMARY
    # -------------------
    st.write("### 💰 Payment Summary")
    st.table(fetchall_dict("""
        SELECT method, SUM(amount) AS total_collected
        FROM payments
        GROUP BY method
    """))

    # -------------------
    # REVENUE PER VENUE
    # -------------------
    st.write("### 🏢 Revenue per Venue")
    st.table(fetchall_dict("""
        SELECT v.name AS venue_name,
               SUM(p.amount) AS revenue
        FROM payments p
        JOIN bookings b ON b.booking_id = p.booking_id
        JOIN venues v ON v.venue_id = b.venue_id
        GROUP BY v.name
        ORDER BY revenue DESC
    """))
