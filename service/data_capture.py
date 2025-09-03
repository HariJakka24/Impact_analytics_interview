from data.employee import EmployeeAttendanceData, EmployeeData

class CaptureEmployeeData:
    employee_data = []

    @classmethod
    def capture(cls, employee_list, payroll_cycle):
        for employee in employee_list:
            cls.employee_data.append(
                EmployeeData(employee.id, employee.name, employee.department, employee.location, payroll_cycle))


class CaptureAttendanceData:
    attendance_data = []

    @classmethod
    def capture(cls, attendance_objects, payroll_cycle):
        attendance_dict = dict()
        for attendance_obj in attendance_objects:
            attendance_dict.setdefault(attendance_obj.employee_id, {}).update({
                'lop': attendance_dict.get(attendance_obj.employee_id, {}).get('lop', 0) + 
                (1 if not attendance_obj.is_present else 0),
                'hop': attendance_dict.get(attendance_obj.employee_id, {}).get('hop', 0) + 
                (1 if not attendance_obj.is_holiday else 0),
            })
        for employee_id, value in attendance_dict.items():
            cls.attendance_data.append(EmployeeAttendanceData(employee_id, payroll_cycle, lop=value.get('lop', 0), hop=value.get('hop', 0)))

            

        

class UpdateAttendance:

    @staticmethod
    def update_attendance(attendance_obj, is_holiday=False, is_present=True, is_working_day=True):
        attendance_obj.is_present = is_present
        attendance_obj.is_holiday = is_holiday
        attendance_obj.is_working_day = is_working_day
