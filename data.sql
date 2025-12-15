-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema airbnb2
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `airbnb2` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE `airbnb2`;

-- -----------------------------------------------------
-- DROP всіх таблиць у правильному порядку
-- -----------------------------------------------------
DROP TABLE IF EXISTS `airbnb2`.`user_roles`;
DROP TABLE IF EXISTS `airbnb2`.`transactions`;
DROP TABLE IF EXISTS `airbnb2`.`booking_requests`;
DROP TABLE IF EXISTS `airbnb2`.`reviews`;
DROP TABLE IF EXISTS `airbnb2`.`bookings`;
DROP TABLE IF EXISTS `airbnb2`.`property_photos`;
DROP TABLE IF EXISTS `airbnb2`.`payment_methods`;
DROP TABLE IF EXISTS `airbnb2`.`properties`;
DROP TABLE IF EXISTS `airbnb2`.`accounts`;
DROP TABLE IF EXISTS `airbnb2`.`locations`;
DROP TABLE IF EXISTS `airbnb2`.`roles`;
DROP TABLE IF EXISTS `airbnb2`.`users`;

-- -----------------------------------------------------
-- Table `airbnb2`.`users`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`users` (
  `user_id` INT NOT NULL AUTO_INCREMENT,
  `full_name` VARCHAR(100) NOT NULL,
  `email` VARCHAR(100) NOT NULL,
  `phone` VARCHAR(20) NULL DEFAULT NULL,
  `created_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`),
  UNIQUE INDEX `email` (`email` ASC) VISIBLE,
  INDEX `idx_users_email` (`email` ASC) VISIBLE,
  INDEX `idx_users_phone` (`phone` ASC) VISIBLE
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`roles`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`roles` (
  `role_id` INT NOT NULL AUTO_INCREMENT,
  `role_name` VARCHAR(50) NOT NULL,
  PRIMARY KEY (`role_id`),
  UNIQUE INDEX `role_name` (`role_name` ASC) VISIBLE
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`locations`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`locations` (
  `location_id` INT NOT NULL AUTO_INCREMENT,
  `country` VARCHAR(100) NULL DEFAULT NULL,
  `city` VARCHAR(100) NULL DEFAULT NULL,
  `address` VARCHAR(255) NULL DEFAULT NULL,
  PRIMARY KEY (`location_id`),
  INDEX `idx_locations_city` (`city` ASC) VISIBLE,
  INDEX `idx_locations_country` (`country` ASC) VISIBLE
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`accounts`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`accounts` (
  `account_id` INT NOT NULL AUTO_INCREMENT,
  `user_id` INT NULL DEFAULT NULL,
  `balance` DECIMAL(12,2) NULL DEFAULT '0.00',
  PRIMARY KEY (`account_id`),
  INDEX `user_id` (`user_id` ASC) VISIBLE,
  CONSTRAINT `accounts_ibfk_1`
    FOREIGN KEY (`user_id`)
    REFERENCES `airbnb2`.`users` (`user_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`properties`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`properties` (
  `property_id` INT NOT NULL AUTO_INCREMENT,
  `owner_id` INT NULL DEFAULT NULL,
  `location_id` INT NULL DEFAULT NULL,
  `title` VARCHAR(150) NULL DEFAULT NULL,
  `description` TEXT NULL DEFAULT NULL,
  `price_per_night` DECIMAL(10,2) NULL DEFAULT NULL,
  `max_guests` INT NULL DEFAULT NULL,
  `created_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`property_id`),
  INDEX `location_id` (`location_id` ASC) VISIBLE,
  INDEX `idx_properties_owner` (`owner_id` ASC) VISIBLE,
  INDEX `idx_properties_price` (`price_per_night` ASC) VISIBLE,
  CONSTRAINT `properties_ibfk_1`
    FOREIGN KEY (`owner_id`)
    REFERENCES `airbnb2`.`users` (`user_id`),
  CONSTRAINT `properties_ibfk_2`
    FOREIGN KEY (`location_id`)
    REFERENCES `airbnb2`.`locations` (`location_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`user_roles`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`user_roles` (
  `user_id` INT NOT NULL,
  `role_id` INT NOT NULL,
  PRIMARY KEY (`user_id`, `role_id`),
  INDEX `role_id` (`role_id` ASC) VISIBLE,
  CONSTRAINT `user_roles_ibfk_1`
    FOREIGN KEY (`user_id`)
    REFERENCES `airbnb2`.`users` (`user_id`),
  CONSTRAINT `user_roles_ibfk_2`
    FOREIGN KEY (`role_id`)
    REFERENCES `airbnb2`.`roles` (`role_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`payment_methods`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`payment_methods` (
  `payment_id` INT NOT NULL AUTO_INCREMENT,
  `user_id` INT NULL DEFAULT NULL,
  `method` ENUM('card', 'paypal', 'bank_transfer') NULL DEFAULT NULL,
  `details` VARCHAR(255) NULL DEFAULT NULL,
  PRIMARY KEY (`payment_id`),
  INDEX `user_id` (`user_id` ASC) VISIBLE,
  CONSTRAINT `payment_methods_ibfk_1`
    FOREIGN KEY (`user_id`)
    REFERENCES `airbnb2`.`users` (`user_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`property_photos`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`property_photos` (
  `photo_id` INT NOT NULL AUTO_INCREMENT,
  `property_id` INT NULL DEFAULT NULL,
  `url` VARCHAR(255) NULL DEFAULT NULL,
  `uploaded_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`photo_id`),
  INDEX `property_id` (`property_id` ASC) VISIBLE,
  CONSTRAINT `property_photos_ibfk_1`
    FOREIGN KEY (`property_id`)
    REFERENCES `airbnb2`.`properties` (`property_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`bookings`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`bookings` (
  `booking_id` INT NOT NULL AUTO_INCREMENT,
  `property_id` INT NULL DEFAULT NULL,
  `renter_id` INT NULL DEFAULT NULL,
  `start_date` DATE NULL DEFAULT NULL,
  `end_date` DATE NULL DEFAULT NULL,
  `status` ENUM('pending', 'confirmed', 'cancelled') NULL DEFAULT 'pending',
  `created_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`booking_id`),
  INDEX `renter_id` (`renter_id` ASC) VISIBLE,
  INDEX `idx_bookings_property` (`property_id` ASC) VISIBLE,
  INDEX `idx_bookings_dates` (`start_date` ASC, `end_date` ASC) VISIBLE,
  INDEX `idx_bookings_status` (`status` ASC) VISIBLE,
  CONSTRAINT `bookings_ibfk_1`
    FOREIGN KEY (`property_id`)
    REFERENCES `airbnb2`.`properties` (`property_id`),
  CONSTRAINT `bookings_ibfk_2`
    FOREIGN KEY (`renter_id`)
    REFERENCES `airbnb2`.`users` (`user_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`reviews`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`reviews` (
  `review_id` INT NOT NULL AUTO_INCREMENT,
  `property_id` INT NULL DEFAULT NULL,
  `user_id` INT NULL DEFAULT NULL,
  `rating` INT NULL DEFAULT NULL,
  `comment` TEXT NULL DEFAULT NULL,
  `created_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`review_id`),
  INDEX `property_id` (`property_id` ASC) VISIBLE,
  INDEX `user_id` (`user_id` ASC) VISIBLE,
  INDEX `idx_reviews_rating` (`rating` ASC) VISIBLE,
  CONSTRAINT `reviews_ibfk_1`
    FOREIGN KEY (`property_id`)
    REFERENCES `airbnb2`.`properties` (`property_id`),
  CONSTRAINT `reviews_ibfk_2`
    FOREIGN KEY (`user_id`)
    REFERENCES `airbnb2`.`users` (`user_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`booking_requests`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`booking_requests` (
  `request_id` INT NOT NULL AUTO_INCREMENT,
  `booking_id` INT NULL DEFAULT NULL,
  `status` ENUM('pending', 'approved', 'rejected') NULL DEFAULT 'pending',
  `created_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`request_id`),
  INDEX `booking_id` (`booking_id` ASC) VISIBLE,
  CONSTRAINT `booking_requests_ibfk_1`
    FOREIGN KEY (`booking_id`)
    REFERENCES `airbnb2`.`bookings` (`booking_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Table `airbnb2`.`transactions`
-- -----------------------------------------------------
CREATE TABLE `airbnb2`.`transactions` (
  `transaction_id` INT NOT NULL AUTO_INCREMENT,
  `booking_id` INT NULL DEFAULT NULL,
  `from_account` INT NULL DEFAULT NULL,
  `to_account` INT NULL DEFAULT NULL,
  `amount` DECIMAL(12,2) NULL DEFAULT NULL,
  `commission` DECIMAL(12,2) NULL DEFAULT NULL,
  `created_at` TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`transaction_id`),
  INDEX `from_account` (`from_account` ASC) VISIBLE,
  INDEX `to_account` (`to_account` ASC) VISIBLE,
  INDEX `idx_transactions_booking` (`booking_id` ASC) VISIBLE,
  CONSTRAINT `transactions_ibfk_1`
    FOREIGN KEY (`booking_id`)
    REFERENCES `airbnb2`.`bookings` (`booking_id`),
  CONSTRAINT `transactions_ibfk_2`
    FOREIGN KEY (`from_account`)
    REFERENCES `airbnb2`.`accounts` (`account_id`),
  CONSTRAINT `transactions_ibfk_3`
    FOREIGN KEY (`to_account`)
    REFERENCES `airbnb2`.`accounts` (`account_id`)
) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci;

-- -----------------------------------------------------
-- Заповнення даними
-- -----------------------------------------------------

-- Вставка користувачів (15 записів)
INSERT INTO `airbnb2`.`users` (`full_name`, `email`, `phone`) VALUES
('John Smith', 'john.smith@email.com', '+380501234567'),
('Maria Garcia', 'maria.garcia@email.com', '+380502345678'),
('David Johnson', 'david.johnson@email.com', '+380503456789'),
('Emma Wilson', 'emma.wilson@email.com', '+380504567890'),
('Michael Brown', 'michael.brown@email.com', '+380505678901'),
('Sofia Martinez', 'sofia.martinez@email.com', '+380506789012'),
('James Davis', 'james.davis@email.com', '+380507890123'),
('Isabella Rodriguez', 'isabella.rodriguez@email.com', '+380508901234'),
('Robert Miller', 'robert.miller@email.com', '+380509012345'),
('Mia Anderson', 'mia.anderson@email.com', '+380501112233'),
('William Taylor', 'william.taylor@email.com', '+380502223344'),
('Charlotte Thomas', 'charlotte.thomas@email.com', '+380503334455'),
('Daniel Moore', 'daniel.moore@email.com', '+380504445566'),
('Amelia Jackson', 'amelia.jackson@email.com', '+380505556677'),
('Alexander White', 'alexander.white@email.com', '+380506667788');

-- Вставка ролей (3 записи)
INSERT INTO `airbnb2`.`roles` (`role_name`) VALUES
('guest'),
('host'),
('admin');

-- Вставка локацій (15 записів)
INSERT INTO `airbnb2`.`locations` (`country`, `city`, `address`) VALUES
('Ukraine', 'Kyiv', '15 Khreshchatyk Street'),
('Ukraine', 'Lviv', '23 Svobody Avenue'),
('Ukraine', 'Odesa', '45 Deribasivska Street'),
('Ukraine', 'Kharkiv', '12 Sumska Street'),
('Poland', 'Warsaw', '88 Marszalkowska Street'),
('Poland', 'Krakow', '34 Florianska Street'),
('Germany', 'Berlin', '56 Unter den Linden'),
('Germany', 'Munich', '78 Marienplatz'),
('France', 'Paris', '101 Champs-Élysées'),
('France', 'Lyon', '23 Rue de la République'),
('Spain', 'Barcelona', '67 La Rambla'),
('Spain', 'Madrid', '89 Gran Via'),
('Italy', 'Rome', '45 Via del Corso'),
('Italy', 'Milan', '12 Via Montenapoleone'),
('Netherlands', 'Amsterdam', '34 Damrak');

-- Вставка рахунків (15 записів)
INSERT INTO `airbnb2`.`accounts` (`user_id`, `balance`) VALUES
(1, 1500.00),
(2, 2300.50),
(3, 750.00),
(4, 4200.00),
(5, 980.75),
(6, 3100.00),
(7, 1850.25),
(8, 2700.00),
(9, 5400.50),
(10, 1200.00),
(11, 3300.00),
(12, 890.00),
(13, 4500.00),
(14, 2150.75),
(15, 3750.00);

-- Вставка властивостей (15 записів)
INSERT INTO `airbnb2`.`properties` (`owner_id`, `location_id`, `title`, `description`, `price_per_night`, `max_guests`) VALUES
(2, 1, 'Cozy Apartment in Kyiv Center', 'Beautiful apartment with city views', 80.00, 4),
(2, 2, 'Historic Loft in Lviv', 'Charming loft in the old town', 65.00, 2),
(4, 3, 'Seaside Villa in Odesa', 'Luxury villa near the beach', 150.00, 6),
(6, 4, 'Modern Studio in Kharkiv', 'Fully equipped studio apartment', 45.00, 2),
(6, 5, 'Warsaw City Apartment', 'Central location, great amenities', 90.00, 4),
(8, 6, 'Krakow Old Town Flat', 'Steps from main square', 75.00, 3),
(8, 7, 'Berlin Designer Loft', 'Stylish loft in trendy neighborhood', 120.00, 4),
(9, 8, 'Munich Bavarian Home', 'Traditional Bavarian house', 110.00, 5),
(9, 9, 'Parisian Apartment', 'Elegant apartment near Eiffel Tower', 180.00, 4),
(11, 10, 'Lyon Riverside Flat', 'Beautiful views of the Rhône', 95.00, 3),
(11, 11, 'Barcelona Beach House', 'Steps from the Mediterranean', 140.00, 6),
(13, 12, 'Madrid Central Studio', 'Perfect for solo travelers', 60.00, 2),
(13, 13, 'Roman Holiday Apartment', 'Near Colosseum and Forum', 130.00, 4),
(14, 14, 'Milan Fashion District Loft', 'In the heart of shopping area', 115.00, 3),
(14, 15, 'Amsterdam Canal House', 'Historic house on the canal', 125.00, 4);

-- Вставка користувач-роль (15 записів)
INSERT INTO `airbnb2`.`user_roles` (`user_id`, `role_id`) VALUES
(1, 1), -- John - guest
(2, 2), -- Maria - host
(3, 1), -- David - guest
(4, 2), -- Emma - host
(5, 1), -- Michael - guest
(6, 2), -- Sofia - host
(7, 1), -- James - guest
(8, 2), -- Isabella - host
(9, 2), -- Robert - host
(10, 1), -- Mia - guest
(11, 2), -- William - host
(12, 1), -- Charlotte - guest
(13, 2), -- Daniel - host
(14, 2), -- Amelia - host
(15, 3); -- Alexander - admin

-- Вставка методів оплати (15 записів)
INSERT INTO `airbnb2`.`payment_methods` (`user_id`, `method`, `details`) VALUES
(1, 'card', 'Visa **** 1234'),
(3, 'card', 'Mastercard **** 5678'),
(5, 'paypal', 'michael.brown@paypal.com'),
(7, 'card', 'Visa **** 9012'),
(10, 'bank_transfer', 'IBAN: UA123456789'),
(12, 'card', 'Mastercard **** 3456'),
(1, 'paypal', 'john.smith@paypal.com'),
(3, 'bank_transfer', 'IBAN: UA987654321'),
(5, 'card', 'Visa **** 7890'),
(7, 'paypal', 'james.davis@paypal.com'),
(10, 'card', 'Mastercard **** 2468'),
(12, 'bank_transfer', 'IBAN: PL135792468'),
(15, 'card', 'Visa **** 1357'),
(1, 'bank_transfer', 'IBAN: DE246813579'),
(5, 'paypal', 'michael.alt@paypal.com');

-- Вставка фотографій властивостей (15 записів)
INSERT INTO `airbnb2`.`property_photos` (`property_id`, `url`) VALUES
(1, 'https://example.com/photos/kyiv-apt-1.jpg'),
(1, 'https://example.com/photos/kyiv-apt-2.jpg'),
(2, 'https://example.com/photos/lviv-loft-1.jpg'),
(3, 'https://example.com/photos/odesa-villa-1.jpg'),
(3, 'https://example.com/photos/odesa-villa-2.jpg'),
(4, 'https://example.com/photos/kharkiv-studio-1.jpg'),
(5, 'https://example.com/photos/warsaw-apt-1.jpg'),
(6, 'https://example.com/photos/krakow-flat-1.jpg'),
(7, 'https://example.com/photos/berlin-loft-1.jpg'),
(8, 'https://example.com/photos/munich-home-1.jpg'),
(9, 'https://example.com/photos/paris-apt-1.jpg'),
(10, 'https://example.com/photos/lyon-flat-1.jpg'),
(11, 'https://example.com/photos/barcelona-house-1.jpg'),
(12, 'https://example.com/photos/madrid-studio-1.jpg'),
(13, 'https://example.com/photos/rome-apt-1.jpg');

-- Вставка бронювань (15 записів)
INSERT INTO `airbnb2`.`bookings` (`property_id`, `renter_id`, `start_date`, `end_date`, `status`) VALUES
(1, 1, '2025-01-15', '2025-01-20', 'confirmed'),
(2, 3, '2025-02-01', '2025-02-05', 'confirmed'),
(3, 5, '2025-02-10', '2025-02-17', 'confirmed'),
(4, 7, '2025-03-01', '2025-03-03', 'confirmed'),
(5, 10, '2025-03-15', '2025-03-20', 'confirmed'),
(6, 12, '2025-04-01', '2025-04-07', 'confirmed'),
(7, 1, '2025-04-10', '2025-04-15', 'pending'),
(8, 3, '2025-05-01', '2025-05-06', 'confirmed'),
(9, 5, '2025-05-15', '2025-05-22', 'confirmed'),
(10, 7, '2025-06-01', '2025-06-05', 'confirmed'),
(11, 10, '2025-06-10', '2025-06-17', 'cancelled'),
(12, 12, '2025-07-01', '2025-07-03', 'confirmed'),
(13, 1, '2025-07-15', '2025-07-20', 'confirmed'),
(14, 3, '2025-08-01', '2025-08-07', 'pending'),
(15, 5, '2025-08-10', '2025-08-15', 'confirmed');

-- Вставка відгуків (15 записів)
INSERT INTO `airbnb2`.`reviews` (`property_id`, `user_id`, `rating`, `comment`) VALUES
(1, 1, 5, 'Amazing apartment! Great location and very clean.'),
(2, 3, 4, 'Nice place, but a bit noisy at night.'),
(3, 5, 5, 'Incredible villa with stunning sea views!'),
(4, 7, 3, 'Decent studio, but smaller than expected.'),
(5, 10, 5, 'Perfect location in Warsaw, highly recommend!'),
(6, 12, 4, 'Lovely flat in the heart of Krakow.'),
(8, 3, 5, 'Beautiful Bavarian house, very authentic!'),
(9, 5, 5, 'Dream apartment in Paris, unforgettable stay!'),
(10, 7, 4, 'Nice riverside location with great views.'),
(12, 12, 3, 'Good value but lacks some amenities.'),
(13, 1, 5, 'Perfect base for exploring Rome!'),
(1, 5, 4, 'Great apartment, would stay again.'),
(3, 1, 5, 'Best vacation rental we have ever had!'),
(5, 7, 4, 'Comfortable and well-equipped apartment.'),
(7, 5, 5, 'Stylish loft in a great Berlin neighborhood!');

-- Вставка заявок на бронювання (15 записів)
INSERT INTO `airbnb2`.`booking_requests` (`booking_id`, `status`) VALUES
(1, 'approved'),
(2, 'approved'),
(3, 'approved'),
(4, 'approved'),
(5, 'approved'),
(6, 'approved'),
(7, 'pending'),
(8, 'approved'),
(9, 'approved'),
(10, 'approved'),
(11, 'rejected'),
(12, 'approved'),
(13, 'approved'),
(14, 'pending'),
(15, 'approved');

-- Вставка транзакцій (15 записів)
INSERT INTO `airbnb2`.`transactions` (`booking_id`, `from_account`, `to_account`, `amount`, `commission`) VALUES
(1, 1, 2, 400.00, 40.00),
(2, 3, 2, 260.00, 26.00),
(3, 5, 4, 1050.00, 105.00),
(4, 7, 6, 90.00, 9.00),
(5, 10, 6, 450.00, 45.00),
(6, 12, 8, 450.00, 45.00),
(8, 3, 9, 550.00, 55.00),
(9, 5, 9, 1260.00, 126.00),
(10, 7, 11, 380.00, 38.00),
(12, 12, 13, 120.00, 12.00),
(13, 1, 13, 650.00, 65.00),
(15, 5, 14, 625.00, 62.50),
(1, 1, 2, 80.00, 8.00),
(3, 5, 4, 150.00, 15.00),
(5, 10, 6, 90.00, 9.00);

-- Відновлення налаштувань
SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;