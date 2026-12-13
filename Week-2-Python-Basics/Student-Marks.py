#Student information
Names=[]
Marks=[]
print("enter the Student name and marks of 10 students:")
for i in range(10):
  name=input(f"Enter the student {i+1} name:")
  marks=int(input(f"Enter the Student{i+1} mark:"))
  Names.append(name)
  Marks.append(marks)

max_marks=max(Marks)
min_marks=min(Marks)
topper=Names[Marks.index(max_marks)]
low_scorer=Names[Marks.index(min_marks)]
arg_marks=sum(Marks)/len(Marks)

above=0
for marks in Marks:
  if marks > arg_marks:
    above+=1
print("--class performance Summary--")
print(f" Topper: {topper} {max_marks} marks")
print(f"Lowest Score: {low_scorer} {min_marks} Marks")
print(f" Class Average Marks: {arg_marks}")
print(f"Students Scorring above Average Marks: {above}")
