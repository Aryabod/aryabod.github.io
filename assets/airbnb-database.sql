-- =============================================================
-- Airbnb-Style Database
-- Course: DLBDSPBDM01 - Build a Data Mart in SQL
-- Student: Aryabod Nikpour
-- Phase 2: Development / Implementation
-- =============================================================

-- =============================================================
-- TABLE CREATION
-- =============================================================

-- SQLite only enforces foreign keys when asked to
PRAGMA foreign_keys = ON;

-- Create Roles table (defines user types: Admin, Host, Guest, etc.)
CREATE TABLE Roles (
    role_id INTEGER PRIMARY KEY,
    role_name VARCHAR(50) NOT NULL
);

-- Create Countries table
CREATE TABLE Countries (
    country_id INTEGER PRIMARY KEY,
    country_name VARCHAR(100) NOT NULL
);

-- Create Cities table (linked to Countries)
CREATE TABLE Cities (
    city_id INTEGER PRIMARY KEY,
    city_name VARCHAR(100) NOT NULL,
    country_id INT NOT NULL,
    FOREIGN KEY (country_id) REFERENCES Countries(country_id)
);

-- Create Social_Networks table (e.g., Facebook, LinkedIn)
CREATE TABLE Social_Networks (
    network_id INTEGER PRIMARY KEY,
    platform_name VARCHAR(50) NOT NULL
);

-- Create Property_Types table (e.g., Apartment, House)
CREATE TABLE Property_Types (
    type_id INTEGER PRIMARY KEY,
    type_name VARCHAR(50) NOT NULL
);

-- Create Room_Types table (e.g., Entire Place, Private Room)
CREATE TABLE Room_Types (
    room_id INTEGER PRIMARY KEY,
    type_name VARCHAR(50) NOT NULL
);

-- Create Payment_Methods table (e.g., Credit Card, PayPal)
CREATE TABLE Payment_Methods (
    method_id INTEGER PRIMARY KEY,
    method_name VARCHAR(50) NOT NULL
);

-- Create Booking_Statuses table (e.g., Pending, Confirmed)
CREATE TABLE Booking_Statuses (
    status_id INTEGER PRIMARY KEY,
    status_name VARCHAR(50) NOT NULL
);

-- Create Amenities table (e.g., Wi-Fi, Pool)
CREATE TABLE Amenities (
    amenity_id INTEGER PRIMARY KEY,
    amenity_name VARCHAR(100) NOT NULL
);

-- Create Promotions table (discount codes and percentages)
CREATE TABLE Promotions (
    promo_id INTEGER PRIMARY KEY,
    promo_code VARCHAR(50) NOT NULL,
    discount_pct REAL NOT NULL
);

-- Create Users table
-- NOTE: referred_by_id is a RECURSIVE RELATIONSHIP that points back to the user_id
-- This lets us track which user invited which other user to the platform
CREATE TABLE Users (
    user_id INTEGER PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    phone_number VARCHAR(20),
    password_hash VARCHAR(255) NOT NULL,
    role_id INT NOT NULL,
    referred_by_id INT DEFAULT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES Roles(role_id),
    FOREIGN KEY (referred_by_id) REFERENCES Users(user_id)
);

-- Create User_Socials table (links users to their social network profiles)
CREATE TABLE User_Socials (
    user_id INT NOT NULL,
    network_id INT NOT NULL,
    profile_url VARCHAR(255),
    PRIMARY KEY (user_id, network_id),
    FOREIGN KEY (user_id) REFERENCES Users(user_id),
    FOREIGN KEY (network_id) REFERENCES Social_Networks(network_id)
);

-- Create Properties table (accommodation listings created by hosts)
CREATE TABLE Properties (
    property_id INTEGER PRIMARY KEY,
    host_id INT NOT NULL,
    type_id INT NOT NULL,
    room_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    price_per_night REAL NOT NULL,
    max_guests INT NOT NULL,
    FOREIGN KEY (host_id) REFERENCES Users(user_id),
    FOREIGN KEY (type_id) REFERENCES Property_Types(type_id),
    FOREIGN KEY (room_id) REFERENCES Room_Types(room_id)
);

-- Create Addresses table (the physical address of each property)
CREATE TABLE Addresses (
    address_id INTEGER PRIMARY KEY,
    property_id INT NOT NULL,
    street_address VARCHAR(255) NOT NULL,
    city_id INT NOT NULL,
    FOREIGN KEY (property_id) REFERENCES Properties(property_id),
    FOREIGN KEY (city_id) REFERENCES Cities(city_id)
);

-- Create Property_Amenities table (which amenities each property has)
CREATE TABLE Property_Amenities (
    property_id INT NOT NULL,
    amenity_id INT NOT NULL,
    PRIMARY KEY (property_id, amenity_id),
    FOREIGN KEY (property_id) REFERENCES Properties(property_id),
    FOREIGN KEY (amenity_id) REFERENCES Amenities(amenity_id)
);

-- Create Photos table (uploaded photos for a property listing)
CREATE TABLE Photos (
    photo_id INTEGER PRIMARY KEY,
    property_id INT NOT NULL,
    photo_url VARCHAR(500) NOT NULL,
    uploaded_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (property_id) REFERENCES Properties(property_id)
);

-- Create Bookings table
-- TRIPLE RELATIONSHIP: guest_id (who) + property_id (what) + method_id (how paid)
CREATE TABLE Bookings (
    booking_id INTEGER PRIMARY KEY,
    guest_id INT NOT NULL,
    property_id INT NOT NULL,
    method_id INT NOT NULL,
    status_id INT NOT NULL,
    promo_id INT DEFAULT NULL,
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    total_price REAL NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (guest_id) REFERENCES Users(user_id),
    FOREIGN KEY (property_id) REFERENCES Properties(property_id),
    FOREIGN KEY (method_id) REFERENCES Payment_Methods(method_id),
    FOREIGN KEY (status_id) REFERENCES Booking_Statuses(status_id),
    FOREIGN KEY (promo_id) REFERENCES Promotions(promo_id)
);

-- Create Payments table (records the charge made to the guest)
CREATE TABLE Payments (
    payment_id INTEGER PRIMARY KEY,
    booking_id INT NOT NULL,
    amount_paid REAL NOT NULL,
    payment_date TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES Bookings(booking_id)
);

-- Create Payouts table (money released to the host 24 hours after guest check-in)
CREATE TABLE Payouts (
    payout_id INTEGER PRIMARY KEY,
    booking_id INT NOT NULL,
    amount REAL NOT NULL,
    payout_date TEXT NOT NULL,
    FOREIGN KEY (booking_id) REFERENCES Bookings(booking_id)
);

-- Create Reviews table
-- TRIPLE RELATIONSHIP: reviewer_id + booking_id (which already links to property)
-- This ensures a user can only review a property they actually stayed at
CREATE TABLE Reviews (
    review_id INTEGER PRIMARY KEY,
    reviewer_id INT NOT NULL,
    booking_id INT NOT NULL,
    rating INT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (reviewer_id) REFERENCES Users(user_id),
    FOREIGN KEY (booking_id) REFERENCES Bookings(booking_id)
);

-- Create Messages table (direct messaging between users on the platform)
CREATE TABLE Messages (
    message_id INTEGER PRIMARY KEY,
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    message_text TEXT NOT NULL,
    sent_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sender_id) REFERENCES Users(user_id),
    FOREIGN KEY (receiver_id) REFERENCES Users(user_id)
);


-- =============================================================
-- INSERT SAMPLE DATA
-- =============================================================

-- Insert Roles
INSERT INTO Roles (role_name) VALUES
('Admin'), ('Host'), ('Guest'), ('Host-Guest'), ('Moderator'),
('Support'), ('Content Manager'), ('Verified Host'), ('New User'), ('Premium Guest'),
('Business Host'), ('Corporate Guest'), ('Superhost'), ('Junior Moderator'), ('Guest Relations'),
('Finance Admin'), ('Property Inspector'), ('SEO Manager'), ('Analytics Manager'), ('Trust & Safety');

-- Insert Countries
INSERT INTO Countries (country_name) VALUES
('Germany'), ('France'), ('United States'), ('United Kingdom'), ('Spain'),
('Italy'), ('Netherlands'), ('Portugal'), ('Japan'), ('Australia'),
('Canada'), ('Brazil'), ('Mexico'), ('Sweden'), ('Norway'),
('Denmark'), ('Switzerland'), ('Austria'), ('Belgium'), ('New Zealand');

-- Insert Cities
-- NOTE: city_id 9 is Malaga (Spain) — used for property 13 (Mediterranean Sea Villa)
INSERT INTO Cities (city_name, country_id) VALUES
('Berlin', 1), ('Munich', 1), ('Paris', 2), ('Lyon', 2), ('New York', 3),
('Los Angeles', 3), ('London', 4), ('Manchester', 4), ('Malaga', 5), ('Barcelona', 5),
('Rome', 6), ('Milan', 6), ('Amsterdam', 7), ('Lisbon', 8), ('Tokyo', 9),
('Sydney', 10), ('Toronto', 11), ('Sao Paulo', 12), ('Mexico City', 13), ('Stockholm', 14);

-- Insert Social Networks
INSERT INTO Social_Networks (platform_name) VALUES
('Facebook'), ('Instagram'), ('LinkedIn'), ('Twitter'), ('TikTok'),
('YouTube'), ('Pinterest'), ('Snapchat'), ('WhatsApp'), ('Reddit'),
('Tumblr'), ('Flickr'), ('Vimeo'), ('Discord'), ('Twitch'),
('Clubhouse'), ('Telegram'), ('Signal'), ('BeReal'), ('Mastodon');

-- Insert Property Types
INSERT INTO Property_Types (type_name) VALUES
('Apartment'), ('House'), ('Villa'), ('Cabin'), ('Studio'),
('Loft'), ('Bungalow'), ('Penthouse'), ('Chalet'), ('Farmhouse'),
('Houseboat'), ('Treehouse'), ('Tiny Home'), ('Cottage'), ('Mansion'),
('Castle'), ('Yurt'), ('Dome'), ('Camper'), ('Hostel Room');

-- Insert Room Types
INSERT INTO Room_Types (type_name) VALUES
('Entire Place'), ('Private Room'), ('Shared Room'), ('Hotel Room'), ('Entire Guesthouse'),
('Entire Villa'), ('Shared Dorm'), ('Private Studio'), ('Entire Cabin'), ('Entire Apartment'),
('Shared Bathroom Room'), ('Private Suite'), ('Master Bedroom'), ('Garden Room'), ('Attic Room'),
('Basement Room'), ('Converted Garage'), ('Annex'), ('Pool House'), ('Coach House');

-- Insert Payment Methods
INSERT INTO Payment_Methods (method_name) VALUES
('Credit Card'), ('Debit Card'), ('PayPal'), ('Bank Transfer'), ('Apple Pay'),
('Google Pay'), ('Klarna'), ('Stripe'), ('Crypto'), ('Cash on Arrival'),
('Revolut'), ('Wise'), ('American Express'), ('Visa'), ('Mastercard'),
('Sofort'), ('iDEAL'), ('Alipay'), ('WeChat Pay'), ('Gift Voucher');

-- Insert Booking Statuses
INSERT INTO Booking_Statuses (status_name) VALUES
('Pending'), ('Confirmed'), ('Cancelled by Guest'), ('Cancelled by Host'), ('Completed'),
('Awaiting Payment'), ('Refunded'), ('Disputed'), ('Checked In'), ('Checked Out'),
('No Show'), ('Rescheduled'), ('On Hold'), ('Expired'), ('Under Review'),
('Partially Refunded'), ('Waitlisted'), ('Rejected'), ('Approved'), ('Archived');

-- Insert Amenities
INSERT INTO Amenities (amenity_name) VALUES
('Wi-Fi'), ('Pool'), ('Air Conditioning'), ('Heating'), ('Kitchen'),
('Free Parking'), ('TV'), ('Washer'), ('Dryer'), ('Balcony'),
('Garden'), ('BBQ Grill'), ('Hot Tub'), ('Gym'), ('Pet Friendly'),
('Smoke Detector'), ('Carbon Monoxide Detector'), ('First Aid Kit'), ('Fire Extinguisher'), ('Wheelchair Accessible');

-- Insert Promotions
INSERT INTO Promotions (promo_code, discount_pct) VALUES
('WELCOME10', 10.00), ('SUMMER20', 20.00), ('WINTER15', 15.00), ('NEWUSER5', 5.00), ('LOYALTY25', 25.00),
('FLASH30', 30.00), ('EARLYBIRD12', 12.00), ('LASTMIN18', 18.00), ('WEEKEND8', 8.00), ('REFER10', 10.00),
('VIP20', 20.00), ('BLACKFRI50', 50.00), ('SPRING10', 10.00), ('AUTUMN15', 15.00), ('NEWYEAR20', 20.00),
('STUDENT10', 10.00), ('BUSINESS5', 5.00), ('LONGSTAY15', 15.00), ('FIRSTBOOK7', 7.00), ('COMEBACK10', 10.00);

-- Insert Users
-- First batch: no referrals (referred_by_id = NULL)
INSERT INTO Users (first_name, last_name, email, phone_number, password_hash, role_id, referred_by_id) VALUES
('Adrian',  'Keller',   'adrian.keller@email.com',   '+491701112233',  'hashed_pw_1',  2, NULL),
('Bianca',  'Weber',    'bianca.weber@email.com',    '+491701223344',  'hashed_pw_2',  3, NULL),
('Cedric',  'Moreau',   'cedric.moreau@email.com',   '+33611112222',   'hashed_pw_3',  2, NULL),
('Daniela', 'Petit',    'daniela.petit@email.com',   '+33622223333',   'hashed_pw_4',  3, NULL),
('Ethan',   'Walker',   'ethan.walker@email.com',    '+12125551001',   'hashed_pw_5',  2, NULL),
('Fiona',   'Harris',   'fiona.harris@email.com',    '+12125551002',   'hashed_pw_6',  3, NULL),
('Gavin',   'Clarke',   'gavin.clarke@email.com',    '+447900111222',  'hashed_pw_7',  2, NULL),
('Hannah',  'Scott',    'hannah.scott@email.com',    '+447900222333',  'hashed_pw_8',  3, NULL),
('Ines',    'Navarro',  'ines.navarro@email.com',    '+34611112222',   'hashed_pw_9',  4, NULL),
('Jordan',  'Castillo', 'jordan.castillo@email.com', '+34622223333',   'hashed_pw_10', 3, NULL);

-- Second batch: users referred by someone from the first batch (recursive relationship)
INSERT INTO Users (first_name, last_name, email, phone_number, password_hash, role_id, referred_by_id) VALUES
('Katja',   'Neumann',  'katja.neumann@email.com',   '+491762223334',  'hashed_pw_11', 3,  1),
('Marco',   'Bianchi',  'marco.bianchi@email.com',   '+393331112223',  'hashed_pw_12', 2,  3),
('Natalia', 'Romano',   'natalia.romano@email.com',  '+393339998887',  'hashed_pw_13', 3,  5),
('Oskar',   'Lindholm', 'oskar.lindholm@email.com',  '+46701112233',   'hashed_pw_14', 2,  7),
('Paige',   'Cooper',   'paige.cooper@email.com',    '+12125551003',   'hashed_pw_15', 3,  2),
('Ryan',    'Tran',     'ryan.tran@email.com',        '+12125551004',   'hashed_pw_16', 4,  6),
('Sakura',  'Ito',      'sakura.ito@email.com',       '+819011122233',  'hashed_pw_17', 3,  9),
('Teresa',  'Silva',    'teresa.silva@email.com',     '+351911122233',  'hashed_pw_18', 2,  3),
('Viktor',  'Gruber',   'viktor.gruber@email.com',    '+436641112233',  'hashed_pw_19', 3,  1),
('Zoe',     'Hartmann', 'zoe.hartmann@email.com',     '+491709998877',  'hashed_pw_20', 3, 14);

-- Insert User_Socials (users linked to their social accounts)
INSERT INTO User_Socials (user_id, network_id, profile_url) VALUES
(1, 1, 'facebook.com/adrian.keller'),   (1, 2, 'instagram.com/adrian_keller'),
(2, 1, 'facebook.com/bianca.weber'),    (3, 3, 'linkedin.com/in/cedricmoreau'),
(4, 2, 'instagram.com/daniela_petit'),  (5, 1, 'facebook.com/ethan.walker'),
(5, 3, 'linkedin.com/in/ethanwalker'),  (6, 4, 'twitter.com/fionaharris'),
(7, 2, 'instagram.com/gavin_clarke'),   (8, 1, 'facebook.com/hannah.scott'),
(9, 3, 'linkedin.com/in/inesnavarro'),  (10, 2, 'instagram.com/jordan_castillo'),
(11, 4, 'twitter.com/katjaneumann'),    (12, 1, 'facebook.com/marco.bianchi'),
(13, 3, 'linkedin.com/in/nataliaromano'), (14, 2, 'instagram.com/oskar_lindholm'),
(15, 1, 'facebook.com/paige.cooper'),   (16, 4, 'twitter.com/ryan_tran'),
(17, 2, 'instagram.com/sakura_ito'),    (18, 3, 'linkedin.com/in/teresasilva');

-- Insert Properties (host listings)
INSERT INTO Properties (host_id, type_id, room_id, title, description, price_per_night, max_guests) VALUES
(1,  1,  1, 'Modern Berlin Loft',           'Stylish loft in central Berlin, minutes from Museum Island.', 88.00,  2),
(3,  2,  1, 'Paris Riverside Apartment',    'Bright apartment with Seine views in the 4th arrondissement.', 155.00, 6),
(5,  3,  6, 'Beverly Hills Retreat',        'Luxury villa with private pool and panoramic LA views.', 475.00, 8),
(7,  6,  2, 'Camden Designer Flat',         'Trendy flat in Camden with original art and exposed brick.', 125.00, 2),
(9,  1,  1, 'Gothic Quarter Studio',        'Charming studio in the heart of Barcelona old town.', 99.00,  4),
(1,  5,  8, 'Berlin Budget Studio',         'Compact and affordable studio near Alexanderplatz.', 58.00,  2),
(12, 4,  9, 'Alpine Munich Cabin',          'Cosy cabin in the Bavarian Alps, perfect for hikers.', 115.00, 5),
(14, 8,  1, 'Stockholm Skyline Penthouse',  'Top-floor penthouse with stunning rooftop views over Stockholm.', 310.00, 4),
(18, 14, 2, 'Lisbon Garden Cottage',        'Quiet cottage with a private garden in Alfama.', 82.00,  3),
(3,  2,  1, 'Provence Country House',       'Peaceful farmhouse surrounded by lavender fields near Lyon.', 145.00, 7),
(5,  7,  1, 'Sunset Hollywood House',       'Classic bungalow with garden terrace, walk to Hollywood Blvd.', 180.00, 4),
(7,  1,  1, 'Northern Quarter Flat',        'Modern flat in Manchester city centre, close to everything.', 78.00,  2),
(9,  3,  1, 'Mediterranean Sea Villa',      'Spacious villa with pool and direct beach access in Malaga.', 330.00, 10),
(16, 4,  1, 'Brooklyn Artist Loft',         'Creative loft space in Williamsburg with exposed beams.', 205.00, 3),
(1,  1,  3, 'Shared Room Mitte',            'Affordable shared room in a friendly flat in Berlin Mitte.', 32.00,  1),
(12, 2,  2, 'Munich Private Suite',         'Clean and comfortable private suite in a family home.', 57.00,  2),
(14, 1,  2, 'Stockholm Cozy Room',          'Quiet private room with kitchen access near the city centre.', 72.00,  2),
(18, 1,  1, 'Lisbon Central Apartment',     'Full apartment in central Lisbon, great transport links.', 105.00, 4),
(3,  9,  1, 'Dolomite Mountain Chalet',     'Stunning ski chalet in the Italian Dolomites with mountain views.', 255.00, 6),
(16, 10, 1, 'Brooklyn Family Apartment',    'Spacious apartment in Brooklyn with easy access to Manhattan.', 225.00, 4);

-- Insert Addresses (one per property)
-- NOTE: property 13 (Mediterranean Sea Villa) uses city_id 9 = Malaga
INSERT INTO Addresses (property_id, street_address, city_id) VALUES
(1,  'Karl-Liebknecht-Str 5',   1),
(2,  'Quai de la Tournelle 12', 3),
(3,  'Mulholland Drive 220',    6),
(4,  'Camden High Street 88',   7),
(5,  'Carrer del Bisbe 14',     10),
(6,  'Alexanderplatz 3',        1),
(7,  'Wendelsteinstr 8',        2),
(8,  'Strandvagen 22',          20),
(9,  'Travessa do Chafariz 6',  14),
(10, 'Route de la Lavande 9',   4),
(11, 'Cahuenga Blvd 540',       6),
(12, 'Tib Street 14',           8),
(13, 'Paseo Maritimo 77',       9),
(14, 'Bedford Ave 204',         5),
(15, 'Rosenthaler Str 55',      1),
(16, 'Schleissheimerstr 12',    2),
(17, 'Hornsgatan 44',           20),
(18, 'Rua do Crucifixo 18',     14),
(19, 'Via Dolomiti 3',          12),
(20, 'Atlantic Ave 88',         5);

-- Insert Property_Amenities
INSERT INTO Property_Amenities (property_id, amenity_id) VALUES
(1, 1), (1, 3), (1, 7),
(2, 1), (2, 4), (2, 5), (2, 8),
(3, 1), (3, 2), (3, 3), (3, 13),
(4, 1), (4, 7),
(5, 1), (5, 3), (5, 5),
(6, 1), (6, 3),
(7, 1), (7, 11), (7, 12),
(8, 1), (8, 3), (8, 10),
(9, 1), (9, 4),
(10, 1), (10, 4), (10, 11),
(11, 1), (11, 2), (11, 5), (11, 6),
(12, 1), (12, 3),
(13, 1), (13, 2), (13, 3), (13, 6),
(14, 1), (14, 3), (14, 7),
(15, 1),
(16, 1), (16, 4),
(17, 1), (17, 4),
(18, 1), (18, 5),
(19, 1), (19, 3), (19, 4),
(20, 1), (20, 3), (20, 7);

-- Insert Photos (at least one per property)
INSERT INTO Photos (property_id, photo_url) VALUES
(1,  'https://cdn.airbnb-clone.com/prop1_main.jpg'),
(1,  'https://cdn.airbnb-clone.com/prop1_living.jpg'),
(2,  'https://cdn.airbnb-clone.com/prop2_main.jpg'),
(3,  'https://cdn.airbnb-clone.com/prop3_main.jpg'),
(3,  'https://cdn.airbnb-clone.com/prop3_pool.jpg'),
(4,  'https://cdn.airbnb-clone.com/prop4_main.jpg'),
(5,  'https://cdn.airbnb-clone.com/prop5_main.jpg'),
(6,  'https://cdn.airbnb-clone.com/prop6_main.jpg'),
(7,  'https://cdn.airbnb-clone.com/prop7_main.jpg'),
(8,  'https://cdn.airbnb-clone.com/prop8_main.jpg'),
(9,  'https://cdn.airbnb-clone.com/prop9_main.jpg'),
(10, 'https://cdn.airbnb-clone.com/prop10_main.jpg'),
(11, 'https://cdn.airbnb-clone.com/prop11_main.jpg'),
(12, 'https://cdn.airbnb-clone.com/prop12_main.jpg'),
(13, 'https://cdn.airbnb-clone.com/prop13_main.jpg'),
(14, 'https://cdn.airbnb-clone.com/prop14_main.jpg'),
(15, 'https://cdn.airbnb-clone.com/prop15_main.jpg'),
(16, 'https://cdn.airbnb-clone.com/prop16_main.jpg'),
(17, 'https://cdn.airbnb-clone.com/prop17_main.jpg'),
(18, 'https://cdn.airbnb-clone.com/prop18_main.jpg'),
(19, 'https://cdn.airbnb-clone.com/prop19_main.jpg'),
(20, 'https://cdn.airbnb-clone.com/prop20_main.jpg');

-- Insert Bookings (triple relationship: guest + property + payment method)
-- Totals calculated from price_per_night * nights, with promo discount where applied
INSERT INTO Bookings (guest_id, property_id, method_id, status_id, promo_id, check_in_date, check_out_date, total_price) VALUES
(2,  1,  1, 5, NULL, '2024-01-10', '2024-01-14', 352.00),   -- Bianca, Modern Berlin Loft, 4 nights
(4,  3,  3, 5,    1, '2024-01-20', '2024-01-25', 2137.50),  -- Daniela, Beverly Hills Retreat, 5n, WELCOME10
(6,  5,  2, 5, NULL, '2024-02-01', '2024-02-05', 396.00),   -- Fiona, Gothic Quarter Studio, 4 nights
(8,  7,  1, 5, NULL, '2024-02-10', '2024-02-13', 345.00),   -- Hannah, Alpine Munich Cabin, 3 nights
(10, 2,  5, 5,    2, '2024-02-15', '2024-02-18', 372.00),   -- Jordan, Paris Riverside Apartment, 3n, SUMMER20
(11, 4,  3, 5, NULL, '2024-03-01', '2024-03-04', 375.00),   -- Katja, Camden Designer Flat, 3 nights
(13, 6,  1, 5,    4, '2024-03-10', '2024-03-12', 110.20),   -- Natalia, Berlin Budget Studio, 2n, NEWUSER5
(15, 8,  6, 5, NULL, '2024-03-20', '2024-03-23', 930.00),   -- Paige, Stockholm Skyline Penthouse, 3 nights
(17, 9,  2, 5, NULL, '2024-04-01', '2024-04-05', 328.00),   -- Sakura, Lisbon Garden Cottage, 4 nights
(19, 10, 1, 5,    3, '2024-04-10', '2024-04-14', 493.00),   -- Viktor, Provence Country House, 4n, WINTER15
(2,  11, 3, 2, NULL, '2024-05-01', '2024-05-05', 720.00),   -- Bianca, Sunset Hollywood House, 4 nights
(4,  12, 1, 5, NULL, '2024-05-10', '2024-05-12', 156.00),   -- Daniela, Northern Quarter Flat, 2 nights
(6,  13, 5, 5,    5, '2024-05-20', '2024-05-25', 1237.50),  -- Fiona, Mediterranean Sea Villa, 5n, LOYALTY25
(8,  14, 2, 5, NULL, '2024-06-01', '2024-06-04', 615.00),   -- Hannah, Brooklyn Artist Loft, 3 nights
(10, 15, 1, 5, NULL, '2024-06-10', '2024-06-12', 64.00),    -- Jordan, Shared Room Mitte, 2 nights
(15, 16, 3, 5,    4, '2024-06-20', '2024-06-23', 162.45),   -- Paige, Munich Private Suite, 3n, NEWUSER5
(17, 17, 1, 2, NULL, '2024-07-01', '2024-07-03', 144.00),   -- Sakura, Stockholm Cozy Room, 2 nights
(19, 18, 6, 5, NULL, '2024-07-10', '2024-07-14', 420.00),   -- Viktor, Lisbon Central Apartment, 4 nights
(20, 19, 5, 5,    2, '2024-07-20', '2024-07-24', 816.00),   -- Zoe, Dolomite Mountain Chalet, 4n, SUMMER20
(11, 20, 1, 5, NULL, '2024-08-01', '2024-08-04', 675.00);   -- Katja, Brooklyn Family Apartment, 3 nights

-- Insert Payments (one per booking — amount matches booking total_price)
INSERT INTO Payments (booking_id, amount_paid, payment_date) VALUES
(1,  352.00,   '2024-01-09 10:00:00'),
(2,  2137.50,  '2024-01-19 14:30:00'),
(3,  396.00,   '2024-01-31 09:00:00'),
(4,  345.00,   '2024-02-09 11:00:00'),
(5,  372.00,   '2024-02-14 08:00:00'),
(6,  375.00,   '2024-02-28 17:00:00'),
(7,  110.20,   '2024-03-09 13:00:00'),
(8,  930.00,   '2024-03-19 10:30:00'),
(9,  328.00,   '2024-03-31 09:45:00'),
(10, 493.00,   '2024-04-09 16:00:00'),
(11, 720.00,   '2024-04-30 11:00:00'),
(12, 156.00,   '2024-05-09 09:00:00'),
(13, 1237.50,  '2024-05-19 14:00:00'),
(14, 615.00,   '2024-05-31 10:00:00'),
(15, 64.00,    '2024-06-09 08:00:00'),
(16, 162.45,   '2024-06-19 09:00:00'),
(17, 144.00,   '2024-06-30 11:00:00'),
(18, 420.00,   '2024-07-09 13:00:00'),
(19, 816.00,   '2024-07-19 10:00:00'),
(20, 675.00,   '2024-07-31 09:00:00');

-- Insert Payouts (host receives ~90% of payment, 24h after guest check-in)
INSERT INTO Payouts (booking_id, amount, payout_date) VALUES
(1,  316.80,   '2024-01-11 10:00:00'),
(2,  1923.75,  '2024-01-21 14:30:00'),
(3,  356.40,   '2024-02-02 09:00:00'),
(4,  310.50,   '2024-02-11 11:00:00'),
(5,  334.80,   '2024-02-16 08:00:00'),
(6,  337.50,   '2024-03-02 17:00:00'),
(7,  99.18,    '2024-03-11 13:00:00'),
(8,  837.00,   '2024-03-21 10:30:00'),
(9,  295.20,   '2024-04-02 09:45:00'),
(10, 443.70,   '2024-04-11 16:00:00'),
(11, 648.00,   '2024-05-02 11:00:00'),
(12, 140.40,   '2024-05-11 09:00:00'),
(13, 1113.75,  '2024-05-21 14:00:00'),
(14, 553.50,   '2024-06-02 10:00:00'),
(15, 57.60,    '2024-06-11 08:00:00'),
(16, 146.21,   '2024-06-21 09:00:00'),
(17, 129.60,   '2024-07-02 11:00:00'),
(18, 378.00,   '2024-07-11 13:00:00'),
(19, 734.40,   '2024-07-21 10:00:00'),
(20, 607.50,   '2024-08-02 09:00:00');

-- Insert Reviews (reviewer must have a booking — triple relationship enforces this)
INSERT INTO Reviews (reviewer_id, booking_id, rating, comment) VALUES
(2,  1,  5, 'Great loft in a perfect Berlin location. Very clean and modern.'),
(4,  2,  4, 'The Beverly Hills villa was stunning. Pool was amazing. A bit far from the city.'),
(6,  3,  5, 'Gothic Quarter is the perfect base for Barcelona. Host was super responsive.'),
(8,  4,  3, 'Cabin was nice but the heating took a while to warm up. Good otherwise.'),
(10, 5,  5, 'Paris was incredible. The apartment had the most beautiful views of the Seine.'),
(11, 6,  4, 'Camden is a great area. Flat was stylish and well equipped. A bit noisy at night.'),
(13, 7,  5, 'Tiny but perfectly clean studio. Ideal for a short Berlin trip.'),
(15, 8,  5, 'Stockholm Penthouse was breathtaking. Views over the whole city.'),
(17, 9,  4, 'Lovely cottage with a real local feel. Teresa left amazing neighbourhood tips.'),
(19, 10, 3, 'Nice countryside house but slightly dated inside. Lavender views made up for it.'),
(2,  11, 5, 'Sunset Hollywood House was everything. Great vibes and a lovely host.'),
(4,  12, 4, 'Northern Quarter Flat was clean and central. Easy access to everything in Manchester.'),
(6,  13, 5, 'Best villa holiday I have had. Mediterranean Sea Villa had direct beach access.'),
(8,  14, 4, 'Brooklyn Artist Loft had loads of character. Perfect NYC base.'),
(10, 15, 3, 'Shared room was basic but totally fine for the price. Hosts were welcoming.'),
(15, 16, 5, 'Munich Private Suite felt like home. Incredibly cosy and well looked after.'),
(17, 17, 2, 'Stockholm Cozy Room was smaller than it looked in the photos. Disappointing.'),
(19, 18, 4, 'Lisbon Central Apartment was great. Clean, central and easy to get around from.'),
(20, 19, 5, 'The Dolomite chalet was magical. Snow on the mountains every single morning.'),
(11, 20, 4, 'Brooklyn Family Apartment was spacious and well equipped. Good value for New York.');

-- Insert Messages (guest-host conversations before and during stays)
INSERT INTO Messages (sender_id, receiver_id, message_text) VALUES
(2,  1,  'Hi Adrian, is the Berlin loft available from January 10th?'),
(1,  2,  'Hi Bianca! Yes it is, feel free to go ahead and book it.'),
(4,  3,  'Hello Cedric, we are a couple. Is the Paris apartment suitable for us?'),
(3,  4,  'Hi Daniela! Absolutely, it is perfect for two people. You will love the views.'),
(6,  5,  'Hi Ethan, is the Beverly Hills villa close to any restaurants?'),
(5,  6,  'Hi Fiona! Yes, Sunset Strip is only a 10 minute drive. Lots of great spots there.'),
(8,  7,  'Do you allow dogs at the Alpine cabin, Gavin?'),
(7,  8,  'Hi Hannah, unfortunately we do not allow pets. Sorry about that!'),
(10, 3,  'Cedric, can we arrange an early check-in around 11am?'),
(3,  10, 'That should be fine Jordan, I will make sure the key is ready for you.'),
(11, 1,  'Adrian, is the Berlin Budget Studio close to public transport?'),
(1,  11, 'Hi Katja! Yes, only a 3 minute walk to the U-Bahn at Alexanderplatz.'),
(13, 12, 'Marco, is the Alpine cabin accessible by car in winter?'),
(12, 13, 'Hi Natalia! Yes, the road is gritted regularly. No problems at all.'),
(15, 14, 'Oskar, is breakfast provided at the Stockholm penthouse?'),
(14, 15, 'Hi Paige! No breakfast I am afraid, but there is a fantastic cafe just downstairs.'),
(17, 18, 'Teresa, what is the best way to get from the airport to your Lisbon cottage?'),
(18, 17, 'Hi Sakura! Take the metro to Terreiro do Paco, then it is a 10 minute walk.'),
(19, 16, 'Ryan, are there supermarkets nearby in Brooklyn?'),
(16, 19, 'Viktor, yes there is a large one just around the corner on Atlantic Ave.');


-- =============================================================
-- TEST QUERIES
-- =============================================================

-- Query 1: All bookings with guest name and property title
-- Shows a full overview of who booked what and when
SELECT
    b.booking_id,
    u.first_name || ' ' || u.last_name AS guest_name,
    p.title AS property_title,
    b.check_in_date,
    b.check_out_date,
    b.total_price,
    bs.status_name
FROM Bookings b
JOIN Users u ON b.guest_id = u.user_id
JOIN Properties p ON b.property_id = p.property_id
JOIN Booking_Statuses bs ON b.status_id = bs.status_id
ORDER BY b.check_in_date;

-- Query 2: All payments with guest and payment method
-- Financial overview of guest charges
SELECT
    pay.payment_id,
    u.first_name || ' ' || u.last_name AS guest_name,
    p.title AS property,
    pay.amount_paid,
    pm.method_name,
    pay.payment_date
FROM Payments pay
JOIN Bookings b ON pay.booking_id = b.booking_id
JOIN Users u ON b.guest_id = u.user_id
JOIN Properties p ON b.property_id = p.property_id
JOIN Payment_Methods pm ON b.method_id = pm.method_id;

-- Query 3: Payouts showing host and release date
-- Checks that hosts received money 24h after guest check-in
SELECT
    po.payout_id,
    host.first_name || ' ' || host.last_name AS host_name,
    p.title AS property,
    po.amount,
    po.payout_date
FROM Payouts po
JOIN Bookings b ON po.booking_id = b.booking_id
JOIN Properties p ON b.property_id = p.property_id
JOIN Users host ON p.host_id = host.user_id
ORDER BY po.payout_date;

-- Query 4: Reviews for a specific property (property_id = 1)
-- Useful for checking guest feedback on a listing
SELECT
    r.review_id,
    u.first_name || ' ' || u.last_name AS reviewer,
    r.rating,
    r.comment,
    r.created_at
FROM Reviews r
JOIN Users u ON r.reviewer_id = u.user_id
JOIN Bookings b ON r.booking_id = b.booking_id
WHERE b.property_id = 1;

-- Query 5: Properties with all their amenities listed
-- Groups amenities per property into a single readable field
SELECT
    p.property_id,
    p.title,
    GROUP_CONCAT(a.amenity_name, ', ') AS amenities
FROM Properties p
JOIN Property_Amenities pa ON p.property_id = pa.property_id
JOIN Amenities a ON pa.amenity_id = a.amenity_id
GROUP BY p.property_id, p.title;

-- Query 6: Average rating per property (best rated first)
-- Helps find top-rated listings on the platform
SELECT
    p.property_id,
    p.title,
    ROUND(AVG(r.rating), 2) AS avg_rating,
    COUNT(r.review_id) AS total_reviews
FROM Properties p
LEFT JOIN Bookings b ON p.property_id = b.property_id
LEFT JOIN Reviews r ON b.booking_id = r.booking_id
GROUP BY p.property_id, p.title
ORDER BY avg_rating DESC;

-- Query 7: Users and who referred them (recursive relationship)
-- Shows the referral chain between users
SELECT
    u.user_id,
    u.first_name || ' ' || u.last_name AS user_name,
    ref.first_name || ' ' || ref.last_name AS referred_by
FROM Users u
JOIN Users ref ON u.referred_by_id = ref.user_id
ORDER BY u.user_id;

-- Query 8: Properties with city and country location
-- Useful for geographic browsing and filtering
SELECT
    p.property_id,
    p.title,
    p.price_per_night,
    addr.street_address,
    c.city_name,
    co.country_name
FROM Properties p
JOIN Addresses addr ON p.property_id = addr.property_id
JOIN Cities c ON addr.city_id = c.city_id
JOIN Countries co ON c.country_id = co.country_id
ORDER BY co.country_name;

-- Query 9: Total revenue per host
-- Shows which hosts earned the most and how many bookings they had
SELECT
    u.first_name || ' ' || u.last_name AS host_name,
    COUNT(b.booking_id) AS total_bookings,
    SUM(po.amount) AS total_payout
FROM Users u
JOIN Properties p ON u.user_id = p.host_id
JOIN Bookings b ON p.property_id = b.property_id
JOIN Payouts po ON b.booking_id = po.booking_id
GROUP BY u.user_id, host_name
ORDER BY total_payout DESC;

-- Query 10: Message history between user 1 (Adrian, host) and user 2 (Bianca, guest)
-- Shows the conversation thread between a guest and host
SELECT
    m.message_id,
    s.first_name || ' ' || s.last_name AS sender,
    r.first_name || ' ' || r.last_name AS receiver,
    m.message_text,
    m.sent_at
FROM Messages m
JOIN Users s ON m.sender_id = s.user_id
JOIN Users r ON m.receiver_id = r.user_id
WHERE (m.sender_id = 1 AND m.receiver_id = 2)
   OR (m.sender_id = 2 AND m.receiver_id = 1)
ORDER BY m.sent_at;
