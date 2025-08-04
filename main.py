'''This is a programme to print the sum of all the digits of a number'''
print("This is a programme to print the sum of all the digits of a number by Abhay14-python.")
while True:
    try:
        n = int(input("Enter the number to find the sum of digits of : "))
        break
    except Exception:
        print("Invalid input \n Please enter a valid input")
n1 = abs(n)
n2 = str(n1)
final = 0
for i in n2:
    i1 = int(i)
    final += i1
if n < 0:
    print(f"The sum of all the digits of {n} is -{final}")
else :
    print(f"The sum of all the digits of {n} is {final}")