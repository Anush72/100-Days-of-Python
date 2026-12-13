# class inventory
import prettytable

class Inventory:
    def __init__(self):
        self.products = {}

    # function to add product
    def add_product(self,item):
        if item.product_id in self.products:
            print('Product already exits')
        else:
            self.products[item.product_id] = item

    # Function to return product
    def search_product(self,product_id):
        return self.products.get(product_id)

    # Function to display product
    def display_products(self,product_id):
        product = self.search_product(product_id)

        if product is not None:
            product.display_product()
        else:
            print("No Product Found")

    # Function to display all the items
    def display_inventory(self):
        table = prettytable.PrettyTable()
        table.field_names = ["Product ID", "Name", "Quantity", "Cost Price", "Sale Price"]
        for product in self.products.values():
            table.add_row([product.product_id, product.name, product.quantity, product.cost_price, product.sale_price])
        print(table)

    # Function to remove product
    def remove_product(self,product_id):
        product = self.search_product(product_id)
        if product is not None:
            self.products.pop(product_id)
        else:
            print('No Product Found')

    # Function to reduce stock
    def reduce_stock(self,product_id,quantity):
        product = self.search_product(product_id)
        if product is not None:
            if product.quantity >= quantity > 0:
                product.quantity -= quantity
                return True
            else:
                print('Invalid Operations. Please check Quantity or Check for Value you put')
                return False
        else:
            print('No Product Found')
            return False
    # Function to restock products
    def restock_products(self,product_id,quantity):
        product = self.search_product(product_id)
        if product is not None:
            if quantity > 0:
                product.quantity += quantity
                return True
            else:
                print('The Quantity is Invalid')
                return False
        else:
            print('No Product Found')
            return False