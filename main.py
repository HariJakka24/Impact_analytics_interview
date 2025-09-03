from employee_creation_service import CreateEmployee
from service.data_capture import CaptureEmployeeData, CaptureAttendanceData, UpdateAttendance
from service.calculation_service import DataConstruction, SalaryCalculation

def print_objects(log, objects_list):
    print(log)
    for obj in objects_list:
        print(obj.__dict__)

def update_attendance(attendance_objects, employee_id, payroll_cycle, holidays=[], absents=[], non_working_days=[]):
    cycle_year, cycle_month = map(int, payroll_cycle.split('-'))
    for each in attendance_objects:
        date = each.date
        if each.employee_id == employee_id and each.date.year == cycle_year and each.date.month == cycle_month:
            is_holiday = False
            if date.day in holidays:
                is_holiday = True
            is_present = True
            if date.day in absents or date.day in holidays or date.day in non_working_days:
                is_present = False
            is_working_day = True
            if date.day in non_working_days:
                is_working_day = False
            attendance_updater.update_attendance(each, is_present=is_present, is_holiday=is_holiday, is_working_day=is_working_day)
    

if __name__ == '__main__':
    #create employees

    employee_creater = CreateEmployee()
    employee_creater.create_employee({'name': 'Hari'}, 10000)
    employee_creater.create_employee({'name': 'Krishna'}, 1000)
    print_objects('employee_objects', employee_creater.employee_list)
    # print_objects('attendance_objects', employee_creater.attendance_list)

    payroll_cycle = '2025-09'
    attendance_updater = UpdateAttendance()
    update_attendance(employee_creater.attendance_list, 
                      employee_creater.employee_list[0].id, payroll_cycle, holidays=[10, 15], absents=[1, 2, 6, 7], non_working_days=[3, 5, 4])
    # print_objects('attendance_objects', employee_creater.attendance_list[1:5])
    employee_data_capturer = CaptureEmployeeData()
    employee_data_capturer.capture(employee_creater.employee_list, payroll_cycle)
    attendance_data_capturer = CaptureAttendanceData()
    attendance_data_capturer.capture(employee_creater.attendance_list, payroll_cycle)
    # print_objects('captured_attendance', attendance_data_capturer.attendance_data)
    # print_objects('captured_employee_data', employee_data_capturer.employee_data)

    salary_dict = DataConstruction.get_salary(employee_creater.salary_list)
    # paid_days = DataConstruction.get_paid_days(attendance_data_capturer.attendance_data)
    salary_calculater = SalaryCalculation(salary_data=salary_dict)
    salary = salary_calculater.calculate(1, payroll_cycle, 
                  employee_creater.attendance_list, arrears=500)
    # salary_calculater.calculate(payroll_cycle, employee_data_capturer.employee_data, salary_dict, paid_days)
    # print_objects('calculated_salaries', salary_calculater.calculated_salaries)
    print(salary.__dict__)
