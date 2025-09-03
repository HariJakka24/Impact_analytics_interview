from data.employee import CalculatedSalary


class DataConstruction:

    @staticmethod
    def get_salary(salary_list):
        res = dict()
        for salary in salary_list:
            res[salary.employee_id] = salary.amount
        return res

    @staticmethod
    def get_paid_days(attendance_data):
        res = dict()
        for attendance in attendance_data:
            res[attendance.employee_id] = attendance
        return res


class SalaryCalculation:
    calculated_salaries = []

    def __init__(self, salary_data=None):
        if not salary_data:
            salary_data = {}
        self.salary_data = salary_data

    # @classmethod
    # def calculate(cls, payroll_cycle, employee_list, structured_salary, attendance_data, base_days=30):
    #     for employee in employee_list:
    #         employee_id = employee.employee_id
    #         emp_structured_salary = structured_salary.get(employee_id, 0)
    #         emp_attendance_data = attendance_data.get(employee_id)
    #         paid_days = 0
    #         if emp_attendance_data:
    #             paid_days = base_days + emp_attendance_data.hop - emp_attendance_data.lop
    #         earned_amount = emp_structured_salary * (paid_days/base_days)
    #         cls.calculated_salaries.append(
    #             CalculatedSalary(employee_id, payroll_cycle, emp_structured_salary, earned_amount))
        

    def calculate(self, employee_id, payroll_cycle, 
                  attendance_list, arrears=0):
        lop_days = 0
        hop_days = 0
        working_days = 0
        present_days = 0
        total_days = 0
        cycle_year, cycle_month = map(int, payroll_cycle.split('-'))
        for each in attendance_list:
            date = each.date
            if each.employee_id == employee_id and each.date.year == cycle_year and each.date.month == cycle_month:
                if not each.is_present:
                    if not each.is_holiday and each.is_working_day:
                        lop_days += 1
                else:
                    present_days += 1
                if each.is_holiday:
                    hop_days += 1
                if each.is_working_day:
                    working_days += 1
                total_days += 1
        print('lop', lop_days, 'hop', hop_days, 'working', working_days, 'present', present_days)
        paid_days = working_days - lop_days
        print('paid', paid_days)
        structured_salary = self.salary_data.get(employee_id, 0)
        earned_amount = structured_salary * (paid_days/working_days)
        earned_amount += arrears
        return CalculatedSalary(employee_id, payroll_cycle, structured_salary, earned_amount, arrears=arrears)


            
            