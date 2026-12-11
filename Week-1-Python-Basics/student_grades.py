# Program 2: Student Marks and Grade Calculator
marks=[]
for i in range(1,6):
  score=float(input(f"enter marks sunject{i} (out of 100):"))
  marks.append(score)
total=sum(marks)
per=(total/500)*100
if per >= 90:
  grade="A"
elif per >= 75:
  grade="B"
elif per >=60:
  grade="C"
else:
  grade="Fail"

print(f"Total Marks: {total}/500")
print(f"Percentage:{per}%")
print(f"Grade:{grade}")
