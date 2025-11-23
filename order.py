class Order:
    def __init__(self,customer,price,coffee):
        self.customer=customer
        self.price= price
        self.coffee=coffee

        @property
        def customer(self):
            return self._customer
        
        
        @customer.setter
        def customer(self,value):
            if isinstance(value,str) and 1<=len(value)<=15:
                self._customer =customer
            else:
                raise ValueError ("name must be a string and between 1 to 15 characters")


        @property
        def price(self):
            return self._value
        
        @price.setter
        def price (self,value):
            if isinstance(value,float) and 1.0 <= price <= 10.0:
                self._price=price
            else:
                raise  ValueError("price must be  float between 1.0 and 10.0")
            

        @property
        def coffee (self):
            return self._coffee
        
        @coffee.setter
        def coffee (self,value):
            if isinstance(value,str) and len(value)>=3:
                self._coffee = coffee
            else:
                raise ValueError("coffee type must be a string and at least 3 characters")

    pass