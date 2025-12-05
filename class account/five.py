class order:
    def __init__(self,id,name,price):
        print("constructor is a special method")
        self.order_id=id
        self.details=name
        self.price=price
    def add_discount(self):
        self.discount=50  
    @classmethod
    def check_avail(cls):
        cls.avail=True   
    def get_orderdetails(self):
        print(self.details)     

o1=order(11,'Mp1',35)
o2=order(12,'Mp2',40)
o3=order(13,'Mp3',45)
o1.add_discount()
o2.add_discount()
o1.check_avail()

print(o1.__dict__)
print(o2.__dict__)
print(o3.__dict__)
print(order.__dict__)
print(o1.details)
o2.get_orderdetails()
o3.get_orderdetails()
print(o3.price)
del o2.price
print(o2.__dict__)
del o3.price
print(o3.__dict__)
del o1.price
print(o1.__dict__)