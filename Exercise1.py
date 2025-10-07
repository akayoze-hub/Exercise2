

attempts = 0
max_attempts = 3
n = None

while attempts < max_attempts:
    user_input = int(input("Enter a number N between 10 to 200 = "))
    number = int(user_input)
    if number > 10 and number < 200:
        n = number
        break
    else: print("Number out of range!")
    attempts += 1

if n is None:
    print("too many invalid attempts")
else: 

    for i in range(1, n+1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)