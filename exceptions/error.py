while True:
    try:
        x = int(input("Type an integer: "))
    except ValueError:
        print("x is not an integer, TRY AGAIN!!!")
    else:
        print(f"x is {x}")
        break