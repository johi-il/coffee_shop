from coffee import Coffee
class Order:
    all = []
    def __init__(self,customer,price,coffee):
        self.customer = customer
        self.price = price
        self.coffee = coffee
        Order.all.append(self)


    @property
    def customer(self):
        return self._customer
    

    @customer.setter
    def customer(self,value):
        from customer import Customer
        if isinstance(value,Customer) :
            self._customer = value
        else:
            raise ValueError ("name must be an instance of customer")


    @property
    def price(self):
        return self._price
    
    @price.setter
    def price (self,value):
        if isinstance(value,(float,int)):
            self._price=float(value)
        else:
            raise  ValueError("price must be  float between 1.0 and 10.0")
        

    @property
    def coffee (self):
        return self._coffee
    
    @coffee.setter
    def coffee (self,value):
        if isinstance(value,Coffee) :
            self._coffee = value
        else:
            raise ValueError("coffee type must be an instance of coffee")
