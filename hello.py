name = input("Ninte peru? ")

while True:
    try:
        hours = int(input("Daily ethra manikkoor padikkum? "))
        
        if 1<=hours <=16:   
            break 
        else:
            print("1 muthal 16 vare ulla number mathram enter cheyyu!")
    except ValueError:
        print("Number mathram type cheyyu, e.g. 5")

print(f"{name}, 24 aazhchayil ekadesham {hours * 7 * 24} manikkoor!")


