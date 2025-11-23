
class Customer:
    def __init__(self,name):
        self.name=name
        self.customer_order=[]
        self.customer_coffees=[]

        @property
        def name (self):
            return self._name
        @name.setter
        def name (self,value):
            if isinstance(value,str) and 1<=len(value)<=15:
                self._name= name
            else:
                raise ValueError("name must be a string with 1 to 15 characters")
        

        def orders(self,order):
            self.customer_order.append(order)
            return self.customer_order
        
        def coffees (self,coffee ):
            self.customer_coffees.append(coffee)
            return self.customer_coffees
        

        def create_order(self, coffee, price):
            order = Order(self, coffee, price) 
            self.customer_order.append(order)
            coffee.orders.append(order)  # Link order to coffee (assuming coffee has an 'orders' list)
        return order