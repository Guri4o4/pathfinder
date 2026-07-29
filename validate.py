class employee:
    raise_amount = 1.02
    num_of_em=0
    def __init__(self,first,last,pay):
        self.first= first
        self.last= last
        self.pay= pay
        self.email = first + "." + last + "@gmail.com"
        employee.num_of_em += 1
        
    def fullname(self):
        return "{} {}".format(self.first,self.last)
    def apply_raise(self):
        return (self.pay *self.raise_amount )
    @classmethod 
    def selraise_amount(cls,amount):
        cls.raise_amount = amount
    @classmethod
    def from_string(cls,empt_str):
        first,last,pay =empt_str.split("-")
        return cls(first,last,int(pay))

emp1=employee("gurjit","singh",500000)         
emp2=employee("Aditya","jagga",78000)
emp3=employee("someone","somebody",63000)
empt_str1='Corey-someone-45000'
new_emp= employee.from_string(empt_str1)
print(new_emp.email)
print(new_emp.__dict__)
print(emp3.fullname())
print(emp1.apply_raise())
print(employee.num_of_em)
