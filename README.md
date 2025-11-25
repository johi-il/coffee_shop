# Coffee Shop OOP Project

## Overview
This project models a simple coffee shop system using Python and Object-Oriented Programming (OOP).  
It defines three main classes:

- **Coffee**: Represents a type of coffee, tracks orders and customers.
- **Customer**: Represents a customer, tracks their orders and coffees.
- **Order**: Represents an order placed by a customer for a coffee at a given price.

The goal is to practice OOP concepts such as:
- Class relationships (Customer ↔ Order ↔ Coffee)
- Properties and validation
- Class methods and tracking instances
- Avoiding circular imports

---

## Project Structure

coffee_shop/ ├── coffee.py # Coffee class ├── customer.py # Customer class ├── order.py # Order class └── main.py # Example usage / test script
Code

## Classes

### Coffee
- Tracks all coffee types (`Coffee.all`)
- Validates name (string, ≥ 3 characters)
- Methods:
  - `orders(order=None)`: add or return orders
  - `customers(customer=None)`: add or return customers
  - `num_orders()`: count orders
  - `average_price()`: average price of all orders

### Customer
- Tracks all customers (`Customer.all`)
- Validates name (string, 1–15 characters)
- Methods:
  - `orders(order)`: add or return orders
  - `coffees(coffee)`: add or return coffees
  - `create_order(coffee, price)`: create a new order
  - `most_aficionado(coffee)`: find the customer who spent the most on a given coffee

### Order
- Tracks all orders (`Order.all`)
- Validates:
  - `customer`: must be a `Customer`
  - `coffee`: must be a `Coffee`
  - `price`: float between 1.0 and 10.0

---


LICENSE

This project is licensed under the MIT License. You are free to use, modify, and distribute this code with proper attribution.

Author: johi-il Contact: i.johilewis@gmail.com