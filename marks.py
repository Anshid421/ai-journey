
name = input("Student-inte peru: ")

while True:
    try:
        mark1 = int(input("Subject 1 mark: "))
        mark2 = int(input("Subject 2 mark: "))
        mark3 = int(input("Subject 3 mark: "))

        if 0 <= mark1 <= 100 and 0 <= mark2 <= 100 and 0 <= mark3 <= 100:
            break
        else:
            print("Ella markum 0 muthal 100 vare aayirikkanam!")

    except ValueError:
        print("Number mathram enter cheyyuka!")

total = mark1 + mark2 + mark3
avg = round(total / 3, 2)

if mark1 < 40 or mark2 < 40 or mark3 < 40:
    grade = "Fail"
elif avg >= 90:
    grade = "A+"
elif avg >= 75:
    grade = "A"
elif avg >= 60:
    grade = "B"
else:
    grade = "Fail"

print(f"{name}: Total {total}, Average {avg}, Grade {grade}")