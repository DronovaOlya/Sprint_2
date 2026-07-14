class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, rest_days, hours = None, email = None):
         self.name = name
         self.hours = hours
         self.rest_days = rest_days
         self.email = email

    @classmethod
    def get_hours(cls, name, rest_days):
        hours = (7 - rest_days) * 8
        return cls(name=name, rest_days=rest_days, hours=hours)
    
    @classmethod
    def get_email(cls, name, rest_days):
        email =  f"{name}@email.com"
        return cls(name=name, rest_days=rest_days, email=email)
    
    @classmethod
    def set_hourly_payment(cls, new_hourly_payment):
         if new_hourly_payment > 0:
             cls.hourly_payment = new_hourly_payment
         
         
    def salary(self):
        if self.hours is None:
            if self.rest_days is not None:
                self.hours = (7 - self.rest_days) * 8
        return self.hours * self.hourly_payment
        

employee = EmployeeSalary(name = "Иван", rest_days = 2)
employee.hours = EmployeeSalary.get_hours(name = "Иван", rest_days = 2).hours
employee.email = EmployeeSalary.get_email(name = "Иван", rest_days = 2).email
employee.set_hourly_payment(500)


print(f"Имя: {employee.name}")
print(f"Часы работы: {employee.hours}")
print(f"Email: {employee.email}")
print(f"Заработная плата: {employee.salary()} рублей")