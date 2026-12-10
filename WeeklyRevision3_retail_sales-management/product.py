# product class

class Product:
    def __init__(self,product_id,name,quantity,cost_price,sale_price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.cost_price = cost_price
        self.sale_price = sale_price
    # Display Product
    def display_product(self):
        print(f"Product ID: {self.product_id}\nname: {self.name}"
              f"\nQuantity: {self.quantity}\nCost Price: {self.cost_price}\nSale Price: {self.sale_price} ")




