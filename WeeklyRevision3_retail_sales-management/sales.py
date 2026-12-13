# Sale Class
from datetime import datetime
from itertools import product

from prettytable import PrettyTable
class Sale:
    def __init__(self,inventory):
        self.inventory = inventory
        self.transactions = []

    # method to store sell product transactions
    def sell_product(self,product_id,quantity):
        transaction = {}
        if self.inventory.reduce_stock(product_id,quantity):
            print('Success sales')
            product = self.inventory.search_product(product_id)
            revenue = quantity * product.sale_price
            total_cost = (quantity*product.cost_price)
            profit = revenue - total_cost
            transaction_id = f"T{len(self.transactions) + 1:03d}"
            transaction['transaction_id'] = transaction_id
            transaction['product_id'] = product.product_id
            transaction['product_name'] = product.name
            transaction['quantity'] = quantity
            transaction['revenue'] = revenue
            transaction['total_cost'] = total_cost
            transaction['profit'] = profit
            transaction['date'] = datetime.now()
            self.transactions.append(transaction)
    # method to display transactions
    def display_transactions(self):
        table = PrettyTable()
        table.field_names = ['Transaction ID','Product ID','Product Name','Quantity','Revenue','Total Cost','Profit','Date']
        for transaction in self.transactions:
            table.add_row([transaction['transaction_id'],transaction['product_id'],transaction['product_name'],transaction['quantity'],transaction['revenue'],transaction['total_cost'],transaction['profit'],transaction['date']])
        print(table)
    # Method to Calculate Total Revenue
    def display_sales_summary(self):
        total_revenue = 0
        total_cost = 0
        total_profit = 0
        total_quantity =  0
        for transaction in self.transactions:
            total_revenue += transaction['revenue']
            total_cost += transaction['total_cost']
            total_profit += transaction['profit']
            total_quantity += transaction['quantity']
        table = PrettyTable()
        table.field_names = (['Total Revenue','Total Cost of Good Sold','Total Profit','Total Quantity'])
        table.add_row([total_revenue,total_cost,total_profit,total_quantity])
        print(table)

    # Method to display_product_sales
    def display_product_sales(self):
        product_sales = {}
        metrics = ["quantity", "revenue", "total_cost", "profit"]

        # Aggregate sales by product
        for transaction in self.transactions:
            product_id = transaction["product_id"]

            if product_id not in product_sales:
                product_sales[product_id] = {
                    "product_name": transaction["product_name"],
                    "quantity": 0,
                    "revenue": 0,
                    "total_cost": 0,
                    "profit": 0
                }

            for metric in metrics:
                product_sales[product_id][metric] += transaction[metric]
        # Create report
        table = PrettyTable()
        table.title = "PRODUCT SALES REPORT"
        table.field_names = [
            "Product ID", "Product Name", "Units Sold",
            "Revenue", "Total Cost", "Gross Profit"]
        for product_id, item in product_sales.items():
            table.add_row([product_id,item["product_name"],item["quantity"],item['revenue'],item['total_cost'],item['profit']])

        print(table)




