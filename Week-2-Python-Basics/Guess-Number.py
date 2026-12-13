#Guess the number gamne
import random
num=random.randint(1,100)
tries=0
while True:
  guess_num=int(input("Enter the Number:"))
  tries+=1
  if guess_num < num:
    print("too low!!")
  elif guess_num > num:
    print("too high!!")
  else:
    print(f"Congratulations! You guessed {num} correctly in {tries} tries.")
    break 
