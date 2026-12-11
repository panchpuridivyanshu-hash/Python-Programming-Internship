#calculator
num1=int(input("enter the first number:"))
num2=int(input("enter the second number:"))
ch=input("enter your chooice(+,-,*,/)")
if ch=="+":
  result=num1+num2
  print(f"Result:{num1}+{num2}={result}")
elif ch=="-":
  result=num1-num2
  print(f"Result:{num1}-{num2}={result}")
elif ch=="*":
  result=num1*num2
  print(f"Result:{num1}*{num2}={result}")
elif ch=="/":
  if num2==0:
    print("can not divide by zero!!")
  else:
    result=num1/num2
    print(f"Result:{num1}/{num2}={result}")
else:
  print("invalid operator!!")
