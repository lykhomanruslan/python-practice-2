def get_integers_from_stdin():
    lst=[]
    while True:
        try:
            x=int(input("Enter an integer: "))
            lst.append(x)
        except KeyboardInterrupt:
            print("Interrupted")
            break
    return lst
