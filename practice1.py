# student_grade.py
# Student Grade Evaluation Program with Average

# Accept marks for 5 subjects
marks_list = []

for i in range(1, 6):
    mark = int(input(f"Enter marks for subject {i}: "))
    marks_list.append(mark)

# Calculate average
average = sum(marks_list) / len(marks_list)

# Determine the grade based on average
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Fail"

# Display average and grade
print(f"Average Marks: {average}")
print(f"Grade: {grade}")
print("students marks:")
#students
