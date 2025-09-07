#1
n = 1
while n <= 1000:
    if (n % 3 != 0):
        n += 1
        continue
    print(n)
    n += 1

#2
while True:
    i = float(input("Enter length in inches:"))
    if i < 0:
        print("Program ended.")
        break
    cm = i * 2.54
    print(f"{i} inches = {cm} cm\n")

#3
num = []
while True:
    give_num = input("Enter a number:")
    if give_num == "":
        print("Program ended.")
        break
    nums = float(give_num)
    num.append(nums)
    print(sorted(num))
    print(sorted(num, reverse=True))

#4
import random
guess = random.randint(1, 10)
while True:
    guess_num = input("Guess a number between 1 and 10: ")
    if guess_num == "":
        print("Game ended.")
        break
    guess_num = int(guess)
    if guess_num < guess:
        print("Too low!")
    elif guess_num > guess:
        print("Too high!")
    else:
        print("Correct! You guessed the number!")
        break

    #5
correct_username = "Ayush Shah"
correct_password = "Syana Luitel"
i = 0
while i < 5:
    username = input("enter your username: ")
    password = input("enter your password: ")
    if username == correct_username and password == correct_password:
        print("welcome")
        break
    else:
        i += 1
        print("enter again")
else:
    print("Access denied")

#6
import random
num_points = int(input("Enter the number of random points to generate: "))
points_inside_circle = 0
for _ in range(num_points):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    if x ** 2 + y ** 2 <= 1:
        points_inside_circle += 1
pi_approx = 4 * points_inside_circle / num_points
print(f"Approximation of pi using {num_points} random points: {pi_approx}")
