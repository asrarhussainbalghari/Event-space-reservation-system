🎉 Event Space Reservation System

Streamlit + Oracle Database

📌 Project Overview

The Event Space Reservation System is a database-driven web application developed using Streamlit (Python) and Oracle Database.
It allows administrators to efficiently manage venues, users, bookings, payments, and generate summary reports through a simple and interactive UI.

This project is suitable for:

Database Management Systems (DBMS) course

Semester / Final Year Project

Oracle + Python integration practice

🚀 Features
🏢 Venue Management

Add new venues

View existing venues

Delete venues (with integrity handling)

Store capacity and hourly rent

👤 User Management

Add users with different roles

View all users

Delete users safely

📅 Booking Management

Create bookings with date & time

Auto-calculate total booking amount

View all bookings

Delete bookings (auto-deletes related payments)

💳 Payment Management

Record payments for bookings

Supports multiple payment methods

Auto receipt handling

View & delete payments

📊 Reports Module

Booking summary by status

Payment summary by method

Revenue per venue report

🛠️ Technologies Used
Technology	Purpose
Python	Backend logic
Streamlit	Web UI
Oracle Database	Data storage
cx_Oracle	Python–Oracle connector
SQL	Database queries
🗂️ Database Tables
1️⃣ Venues
(venue_id, name, location, capacity, rent_per_hour)

2️⃣ Users
(user_id, name, email, phone, user_type)

3️⃣ Bookings
(booking_id, user_id, venue_id,
 booking_start, booking_end,
 status, total_amount, created_at)

4️⃣ Payments
(payment_id, booking_id, amount,
 payment_date, method, receipt_no)

🔗 Database Relationships

Users → Bookings (One-to-Many)

Venues → Bookings (One-to-Many)

Bookings → Payments (One-to-Many)

Foreign key constraints ensure data integrity.

🖥️ Application Interface

The Streamlit UI includes:

Sidebar navigation menu

Forms for CRUD operations

Expanders for clean UI

Tables for live database view

Automatic calculations & summaries

⚙️ Setup Instructions
🔹 Prerequisites

Python 3.9+

Oracle Database (XE recommended)

Oracle Instant Client

Streamlit

🔹 Install Required Libraries
pip install streamlit cx_Oracle

🔹 Update Database Credentials

In app.py:

DB_USER = "MYUSER"
DB_PASS = "mypass"
DB_DSN  = "127.0.0.1/XE"

🔹 Run the Application
streamlit run app.py

📊 Reports Included

Total bookings by status

Total payments by method

Revenue generated per venue

✅ Key Learning Outcomes

Oracle database design & constraints

Python–Oracle integration

CRUD operations using Streamlit

Transaction handling

Report generation using SQL

Real-world DBMS workflow

🔮 Future Enhancements

User authentication & roles

Online payment gateway

Booking conflict detection

Export reports (PDF/Excel)

Admin dashboard analytics

👨‍💻 Developed By

Asrar Hussain
Event Space Reservation System
Streamlit + Oracle DB Project

📜 License

This project is for educational purposes only.