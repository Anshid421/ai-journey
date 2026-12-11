name = input("Ninte peru? ")

while True:
    try:
        hours = int(input("Daily ethra manikkoor padikkum? "))
        break          # shariyaaya number kitti, loop nirthu
    except ValueError:
        print("Number mathram type cheyyu, e.g. 5")

print(f"{name}, 24 aazhchayil ekadesham {hours * 7 * 24} manikkoor!")