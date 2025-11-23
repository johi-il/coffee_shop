class Coffee:
    def __init__(self,name):
        self.name=name
        order_list=[]
        customer_list = []

        @property
        def name (self):
            return self.name
        @name.setter
        def name (self,value):
            if isinstance(value,str) and len(value)>=3:
                self._name = name
            else:
                raise ValueError("coffee name must be a string and more than 3 characters. ")
            

        def orders(self,order):
            self.order_list.append(order)
            return order_list
        
        def customers (self,customer):
            self.customer_list.append(customer)
            return customer_list
        
        def num_orders(self):
            order_count =len(order_list)
            return order_count
        
        def average_price(self,):
            if not self.orders:
                return 0
        total = sum(order.price for order in self.orders)
        average = total / len(self.orders)
        return average
