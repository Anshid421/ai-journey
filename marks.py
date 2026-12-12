
name = input("Student-inte peru: ")

while True:
    try:
        mark1 = int(input("Subject 1 mark: "))
        if 0 <= mark1 <= 100:
            break
        else:
            print("0 muthal 100 vare mark venam!")
    except ValueError:
        print("Number mathram enter cheyyuka!")

while True:
    try:
        mark2 = int(input("Subject 2 mark: "))
        if 0 <= mark2 <= 100:
            break
        else:
            print("0 muthal 100 vare mark venam!")
    except ValueError:
        print("Number mathram enter cheyyuka!")

while True:
    try:
        mark3 = int(input("Subject 3 mark: "))
        if 0 <= mark3 <= 100:
            break
        else:
            print("0 muthal 100 vare mark venam!")
    except ValueError:
        print("Number mathram enter cheyyuka!")

total = mark1 + mark2 + mark3

avg = total / 3
avg = round(avg, 2)

if mark1 < 40 or mark2 < 40 or mark3 < 40:
    print(f"{name}: Total {total}, Average {avg}, Grade Fail")

elif avg >= 90:
    print(f"{name}: Total {total}, Average {avg}, Grade A+")

elif avg >= 75:
    print(f"{name}: Total {total}, Average {avg}, Grade A")

elif avg >= 60:
    print(f"{name}: Total {total}, Average {avg}, Grade B")

else:
    print(f"{name}: Total {total}, Average {avg}, Grade Fail")
