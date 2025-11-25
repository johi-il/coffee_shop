from coffee import Coffee

class Customer:
    all = []
    def __init__(self,name):
        self.name=name
        self.customer_order=[]
        self.customer_coffees=[]
        Customer.all.append(self)

    @property
    def name (self):
        return self._name
    @name.setter
    def name (self,value):
        if isinstance(value,str) and 1<=len(value)<=15:
            self._name= value
        else:
            raise ValueError("name must be a string with 1 to 15 characters")
    

    def orders(self,order):
        self.customer_order.append(order)
        return self.customer_order
    
    def coffees (self,coffee ):
        self.customer_coffees.append(coffee)
        return self.customer_coffees
    

    def create_order(self, coffee, price):
        from order import Order
        order=Order(self, price, coffee)  # Corrected argument order
        self.customer_order.append(order)
        return order
    
    @classmethod
    def most_aficionado(cls,coffee):
        from order import Order
        coffee_orders = [order for order in Order.all if order.coffee == coffee]

        if not coffee_orders:
            return None

        # spending per customer
        spending = {}
        for order in coffee_orders:
            spending[order.customer] = spending.get(order.customer, 0) + order.price

        # return customer with max spend
        return max(spending, key=spending.get)














latte = Coffee("Latte")
alice = Customer("Alice")
bob = Customer("Bob")

alice.create_order(latte, 5.0)
bob.create_order(latte, 7.0)

print(latte.num_orders())          # 2
print(latte.average_price())       # 6.0
print(Customer.most_aficionado(latte).name)  # Bob
