CREATE DATABASE IF NOT EXISTS bakery;
USE bakery;

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO products (name, price, quantity) VALUES
('Chocolate Cake', 1200.00, 5),
('Cupcake', 150.00, 20),
('Croissant', 250.00, 10),
('Brownie', 200.00, 15),
('Red Velvet Cake', 850.00, 10);
