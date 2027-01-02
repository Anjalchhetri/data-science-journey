from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self,name,employee_id):
        self.name=name
        self._employee_id=employee_id
    def get_employee_id(self):
        return self._employee_id
    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, name,employee_id,monthlysalary):
        super().__init__(name,employee_id)
        self.monthlysalary=monthlysalary
    def calculate_salary(self):
        return self.monthlysalary


    
class PartTimeEmployee(Employee):
    def __init__(self, name,employee_id,workinghour,hourlyrate):
        super().__init__(name,employee_id)
        self.workinghour=workinghour
        self.hourlyrate=hourlyrate
    def calculate_salary(self):
        return self.workinghour*self.hourlyrate
    
employees=[
    FullTimeEmployee("Ram ",101,40000),
    PartTimeEmployee("Sita",102,120,250),
    FullTimeEmployee("Hari",103,35000),
]

total=0
print("========== EMPLOYEE PAYROLL REPORT ==========")
for i in employees:
    salary=i.calculate_salary()
    total+=salary
    print(i.get_employee_id(),i.name,salary)
print("total enployee:" ,len(employees))
print("total payroll: ",total)
print("average salary", total/len(employees))
print("==============================================")