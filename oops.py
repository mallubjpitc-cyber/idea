
class shopping_cart:
    def __init__(self,product_id,price,name ,quantity):
        self.product_id = product_id 
        self.price = price
        self.name = name
        self.quantity = quantity

    def display(self):
        print("product_id:",self.product_id)  
        print("price:",self.price)
        print("name:",self.name)
        print("quantity:",self.quantity)

product1 = shopping_cart(101,50,"book",3)
product1.display()