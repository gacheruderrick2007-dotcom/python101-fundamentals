name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = int(input("Enter your marks: "))

if age < 18:
    print("Minor")
else:
    print("Adult")

if marks >= 90:
    output = "A"
elif marks >= 75:
    output = "B"
elif marks >= 50:
    output = "C"
else:
    output = "Fail"

for i in range(1, 31):
    if i % 3 == 0:
        print(f"{i} is divisible by 3")
    else:
        print(f"{i} is NOT divisible by 3")
        print(f"count the numbers divisble by 3" )

text = input("Enter a string: ")
print("Number of characters:", len(text))
vowels = "aeiou"
if text.lower() == "Dad".lower:
    output = "Palindrome"
else:
    output = "Not a palindrome"

numbers = [5, 56, 76, 48, 65]
def analyze_list(numbers):
    largest = max(numbers)
    total = sum(numbers)
    return largest, total
largest, total = analyze_list(numbers)

print("Largest number:", largest)
print("Sum of elements:", total)
student = {
    "name":"Derrick Mwangi",
    "age":19,
    "marks":8
}

class BankAccount:
    def __init__(self, balance=0):
        if balance < 0:
            print("balance cannot be negative")
        self.__balance = balance  

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be greater than 0")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be greater than 0")
        if amount > self.__balance:
            print("Insufficient balance")
        self.__balance -= amount

    def get_balance(self):
        return self.__balance

print("=================================================")
print(output)
print("=================================================")






