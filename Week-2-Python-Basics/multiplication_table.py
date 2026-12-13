#Multiolication Table Program
num=int(input("enter the number:"))
print(f"\n--- Multiplication Table of {num} ---")
for i in range(1,11):
  multi=num*i
  print(f"{num} * {i} = {multi}")
