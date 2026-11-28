name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Hi {name}, you are {age} years old.")

if age <= 12:
    print("You are Kid")
elif (age > 12) and (age < 20):
    print("Your an Teenager")
else:
    print("Your an Adult")