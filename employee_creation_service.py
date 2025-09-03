from datetime import date, timedelta
import calendar
from data.employee import Employee, Attendance, Salary

class CreateEmployee:
    employee_list = []
    attendance_list = []
    salary_list = []

    @classmethod
    def create_employee(cls, employee_details, amount):
        employee_details['id'] = len(cls.employee_list) + 1
        emp_obj = Employee(**employee_details)
        cls.employee_list.append(emp_obj)
        cls.create_attendance(emp_obj.id)
        cls.create_salary(emp_obj.id, amount)
    
    @classmethod
    def create_attendance(cls, employee_id, payroll_cycle='2025-09'):
        year, month = map(int, payroll_cycle.split('-'))
        num_days = calendar.monthrange(year, month)[1]
        for day in range(1, num_days + 1):
            my_date = date(year, month, day)
            cls.attendance_list.append(Attendance(my_date, employee_id))
    
    @classmethod
    def create_salary(cls, amount, employee_id):
        cls.salary_list.append(Salary(amount, employee_id))
    
