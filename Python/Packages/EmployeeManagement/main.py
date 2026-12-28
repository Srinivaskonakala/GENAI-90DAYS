from employee.details import employee_details as d
from employee.salary import calculate_salary as s
from employee.attendance import attendance_status as a

d("Srinivas",201)
print("Salary:",s(10000,5000))
print("Attendance Status:",a(27))