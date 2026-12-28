from student.details import student_details
from student.marks import total_marks
from student.result import calculate_percentage,check_result

student_details("Srinivas","23BH1A05B5")

total = total_marks(90,87,69)

percentage = calculate_percentage(total)

result = check_result(percentage)

print("Total Marks:",total)
print("Percentage:",percentage)
print("Result:",result)