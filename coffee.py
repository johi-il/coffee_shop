class Coffee:
    all = []
    def __init__(self,name):
        self.name=name
        self.order_list=[]
        self.customer_list = []
        Coffee.all.append(self)

    @property
    def name (self):
        return self._name
    
    @name.setter
    def name (self,value):
        if isinstance(value,str) and len(value)>=3:
            self._name = value
        else:
            raise ValueError("coffee name must be a string and more than 3 characters. ")
        

    def orders(self,order=None):
        if order:
            self.order_list.append(order)
        return self.order_list
    
    def customers (self,customer=None):
        if customer:
            self.customer_list.append(customer)
        return self.customer_list
    
    def num_orders(self):
        order_count =len(self.order_list)
        return order_count
    
    def average_price(self):
        coffee_orders = self.orders()
        if not coffee_orders:
            return 0
        total = sum(order.price for order in coffee_orders)
        return total / len(coffee_orders)
    










