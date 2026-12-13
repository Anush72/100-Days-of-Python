from product import Product
from inventory import Inventory
from sales import Sale

# Create products
product1 = Product("P001", "Laptop", 30, 800, 1000)
product2 = Product("P002", "Mouse", 50, 30, 50)

# Create inventory
inventory = Inventory()
inventory.add_product(product1)
inventory.add_product(product2)

# Create Sale object
sale = Sale(inventory)

# Test 1: Successful Laptop sale
sale.sell_product("P001", 3)

# Test 2: Successful Mouse sale
sale.sell_product("P002", 5)

# Test 3: Insufficient stock
sale.sell_product("P001", 50)

# Test 4: Negative quantity
sale.sell_product("P001", -5)

# Test 5: Zero quantity
sale.sell_product("P001", 0)

# Test 6: Nonexistent product
sale.sell_product("P999", 2)

# Test 7: Another successful Laptop sale
sale.sell_product("P001", 2)

# Display final inventory
inventory.display_inventory()

sale.display_transactions()
sale.display_sales_summary()
sale.display_product_sales()