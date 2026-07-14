-- I'll build TravelX as a complete Eclipse Dynamic Web Project. Since this is a Java/JSP/MySQL project (not React), I'll place all files under `/app/TravelX/` structured for direct Eclipse import. Let me plan:

-- **Project structure:**
-- - `src/main/java/com/travelx/` → models, DAOs, servlets, DB connection, auth filter
-- - `src/main/webapp/` → JSP pages + CSS + WEB-INF/web.xml
-- - `database/travelx_schema.sql` → MySQL schema + seed
-- - `README.md` → step-by-step Eclipse setup

-- **Decisions applied:**
-- - 8 pages: Home, Listings, Listing Details, Booking, My Bookings, Add Property, My Properties, Profile + Login/Signup
-- - Single role — any user can browse, book, and list properties (satisfies both guest & host)
-- - Mock payment (marks booking as "Paid")
-- - Property images via URL
-- - Bootstrap 5 CDN + custom CSS

-- Creating all files in parallel now:
-- Action: file_editor create /app/TravelX/database/travelx_schema.sql --file-text "-- ===========================================================
-- TravelX - MySQL Schema and Seed Data
-- ===========================================================
-- Run this in MySQL Workbench or command line before starting.
-- Command line:  mysql -u root -p < travelx_schema.sql
-- ===========================================================

DROP DATABASE IF EXISTS travelx_db;
CREATE DATABASE travelx_db;
USE travelx_db;

-- -----------------------------------------------------------
-- Users table (single role - can browse, book, and list)
-- -----------------------------------------------------------
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    bio VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------------
-- Properties table
-- -----------------------------------------------------------
CREATE TABLE properties (
    id INT AUTO_INCREMENT PRIMARY KEY,
    host_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    city VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    property_type VARCHAR(50),
    bedrooms INT DEFAULT 1,
    bathrooms INT DEFAULT 1,
    max_guests INT DEFAULT 2,
    price_per_night DECIMAL(10,2) NOT NULL,
    image_url VARCHAR(500),
    amenities VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (host_id) REFERENCES users(id) ON DELETE CASCADE
);

-- -----------------------------------------------------------
-- Bookings table
-- -----------------------------------------------------------
CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    guest_id INT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,
    guests INT DEFAULT 1,
    total_price DECIMAL(10,2) NOT NULL,
    status VARCHAR(20) DEFAULT 'CONFIRMED',
    payment_status VARCHAR(20) DEFAULT 'PAID',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (property_id) REFERENCES properties(id) ON DELETE CASCADE,
    FOREIGN KEY (guest_id) REFERENCES users(id) ON DELETE CASCADE
);

-- -----------------------------------------------------------
-- Seed data
-- -----------------------------------------------------------
INSERT INTO users (name, email, password, phone, bio) VALUES
('Demo User', 'demo@travelx.com', 'demo123', '9876543210', 'Loves traveling and hosting.'),
('Aarav Sharma', 'aarav@travelx.com', 'pass123', '9876500001', 'Host of scenic mountain stays.'),
('Priya Patel', 'priya@travelx.com', 'pass123', '9876500002', 'Beach lover and travel blogger.');

INSERT INTO properties (host_id, title, description, city, country, property_type, bedrooms, bathrooms, max_guests, price_per_night, image_url, amenities) VALUES
(2, 'Cozy Mountain Cabin', 'A warm wooden cabin nestled in the Himalayas with breathtaking views and a fireplace to relax after a day of trekking.', 'Manali', 'India', 'Cabin', 2, 1, 4, 2500.00, 'https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800', 'WiFi, Fireplace, Parking, Kitchen'),
(2, 'Riverside Wooden Villa', 'Peaceful villa on the banks of a flowing river. Ideal for weekend getaways and quiet retreats.', 'Rishikesh', 'India', 'Villa', 3, 2, 6, 4200.00, 'https://images.unsplash.com/photo-1512918728675-ed5a9ecdebfd?w=800', 'WiFi, River view, Parking, Balcony'),
(3, 'Beachfront Apartment', 'Stunning apartment right on the beach with panoramic sea views and modern interiors.', 'Goa', 'India', 'Apartment', 2, 2, 4, 3800.00, 'https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=800', 'WiFi, Sea view, Pool, AC'),
(3, 'Modern City Loft', 'Stylish loft in the heart of the city, walking distance to cafes, shops, and metro.', 'Bengaluru', 'India', 'Loft', 1, 1, 2, 2200.00, 'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=800', 'WiFi, AC, Workspace, Kitchen'),
(2, 'Heritage Haveli Suite', 'Live like royalty in a restored heritage haveli with hand-painted walls and traditional Rajasthani decor.', 'Jaipur', 'India', 'Heritage', 2, 2, 4, 5200.00, 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800', 'WiFi, Breakfast, Courtyard, AC'),
(3, 'Backwater Houseboat', 'Traditional Kerala houseboat drifting through serene backwaters with home-cooked meals on board.', 'Alleppey', 'India', 'Houseboat', 1, 1, 2, 4800.00, 'https://images.unsplash.com/photo-1602391833977-358a52198938?w=800', 'Meals, Guide, Fishing, Deck');

-- ===========================================================
-- Done. Verify with:
--   USE travelx_db;
--   SELECT * FROM users;
--   SELECT * FROM properties;
-- ===========================================================
