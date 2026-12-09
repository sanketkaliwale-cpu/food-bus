-- Food Bus starter menu: 23 items copied from the current app.py menu.
-- Prices are the current demo prices in INR. Review them before accepting real orders.
-- Re-running this script updates the matching menu item's category, description and price.

INSERT INTO menu_items (name, category, price, description, is_available)
VALUES
    ('Margherita Pizza', 'Pizza', 99.00, 'Classic tomato and cheese pizza', TRUE),
    ('Veg Loaded Pizza', 'Pizza', 119.00, 'Pizza topped with mixed vegetables', TRUE),
    ('Cheese Corn Pizza', 'Pizza', 119.00, 'Pizza with cheese and sweet corn', TRUE),
    ('Classic Veg Burger', 'Burger', 59.00, 'Vegetable patty burger', TRUE),
    ('Veg Cheese Burger', 'Burger', 79.00, 'Vegetable burger with cheese', TRUE),
    ('Chicken Burger', 'Burger', 99.00, 'Chicken patty burger', TRUE),
    ('Veg Grilled Sandwich', 'Sandwiches', 59.00, 'Grilled vegetable sandwich', TRUE),
    ('Veg Cheese Sandwich', 'Sandwiches', 79.00, 'Grilled sandwich with cheese', TRUE),
    ('Egg Cheese Sandwich', 'Sandwiches', 89.00, 'Egg and cheese grilled sandwich', TRUE),
    ('French Fries', 'Snacks', 59.00, 'Crispy salted potato fries', TRUE),
    ('Vada Pav', 'Snacks', 25.00, 'Mumbai-style potato vada pav', TRUE),
    ('Veg Momos', 'Momos & Chinese', 69.00, 'Steamed vegetable momos', TRUE),
    ('Chicken Momos', 'Momos & Chinese', 99.00, 'Steamed chicken momos', TRUE),
    ('Veg Hakka Noodles', 'Momos & Chinese', 89.00, 'Indo-Chinese vegetable noodles', TRUE),
    ('Egg Hakka Noodles', 'Momos & Chinese', 99.00, 'Hakka noodles with egg', TRUE),
    ('Veg Fried Rice', 'Momos & Chinese', 89.00, 'Indo-Chinese vegetable fried rice', TRUE),
    ('Egg Fried Rice', 'Momos & Chinese', 99.00, 'Fried rice with egg', TRUE),
    ('Veg Manchurian', 'Momos & Chinese', 99.00, 'Vegetable Manchurian starter', TRUE),
    ('Egg Roll', 'Rolls', 79.00, 'Indian-style egg roll', TRUE),
    ('Chicken Roll', 'Rolls', 99.00, 'Indian-style chicken roll', TRUE),
    ('Chicken Biryani', 'Quick Meals', 129.00, 'Chicken biryani meal', TRUE),
    ('Cold Coffee', 'Drinks', 60.00, 'Chilled coffee', TRUE),
    ('Fresh Lime Soda', 'Drinks', 35.00, 'Fresh lime soda', TRUE)
ON CONFLICT (name) DO UPDATE SET
    category = EXCLUDED.category,
    price = EXCLUDED.price,
    description = EXCLUDED.description,
    is_available = EXCLUDED.is_available,
    updated_at = NOW();

-- Verify the inserted menu and prices.
SELECT id, name, category, price, is_available
FROM menu_items
ORDER BY id;
