# product class
import prettytable

class Product:
    def __init__(self,product_id,name,quantity,cost_price,sale_price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.cost_price = cost_price
        self.sale_price = sale_price
    # Display Product
    def display_product(self):
        table = prettytable.PrettyTable()
        table.field_names = ["Product ID", "Name", "Quantity", "Cost Price", "Sale Price"]
        table.add_row([self.product_id,self.name,self.quantity,self.cost_price,self.sale_price])
        print(table)




