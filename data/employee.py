class Employee:
    def __init__(self, id, name, email=None, mobile=None, department=None, location=None):
        self.id = id
        self.name =name
        self.email = email
        self.mobile = mobile
        self.department = email
        self.location = mobile
    
    def __str__(self):
        return self.name


class Attendance:
    def __init__(self, date, employee_id, is_present=False, is_leave_applied=False, is_holiday=False, is_working_day=True):
        self.date =date
        self.is_present = is_present
        self.is_leave_applied = is_leave_applied
        self.employee_id = employee_id
        self.is_holiday = is_holiday
        self.is_working_day = is_working_day
    
    def __str__(self):
        return self.employee_id + " " + self.date

class EmployeeData:
    def __init__(self, employee_id, name, department, location, payroll_cycle):
        self.employee_id = employee_id
        self.department = department
        self.location = location
        self.payroll_cycle = payroll_cycle

class EmployeeAttendanceData:
    def __init__(self, employee_id, payroll_cycle, arrears=0, lop=0, hop=0):
        self.employee_id = employee_id
        self.lop = lop
        self.hop = hop
        self.arrears = arrears
        self.payroll_cycle = payroll_cycle

class Salary:
    def __init__(self, employee_id, amount):
        self.amount = amount
        self.employee_id = employee_id
    
    def __str__(self):
        return self.employee_id + " " + self.amount

class CalculatedSalary:
    def __init__(self, employee_id, payroll_cycle, structured_amount, earned_amount, arrears=0):
        self.employee_id = employee_id
        self.structured_amount = structured_amount
        self.earned_amount = earned_amount
        self.payroll_cycle = payroll_cycle
        self.arrears = arrears
    
    def __str__(self):
        return self.employee_id + " " + self.payroll_cycle + " " + self.earned_amount

