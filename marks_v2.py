
name = input("Student-inte peru: ")

subjects = ["Maths", "Science", "English", "Computer", "Malayalam"]

marks = []

def get_mark(subject):
    while True:
        try:
            mark = int(input(f"{subject} mark: "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("0 muthal 100 vare mark enter cheyyuka!")

        except ValueError:
            print("Number mathram enter cheyyuka!")


def get_grade(avg, marks):

    if min(marks) < 40:
        return "Fail"

    elif avg >= 90:
        return "A+"

    elif avg >= 75:
        return "A"

    elif avg >= 60:
        return "B"

    else:
        return "Fail"


for subject in subjects:
    mark = get_mark(subject)
    marks.append(mark)


total = sum(marks)
avg = round(total / 5, 2)

grade = get_grade(avg, marks)

print(f"{name}: Total {total}, Average {avg}, Grade {grade}")


# Bonus

highest = marks.index(max(marks))

print(f"Highest mark: {subjects[highest]}")