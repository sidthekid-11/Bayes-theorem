def t1(a,b):
    if a == 1:
        pa = 0.2
        if b == 1:
            bga = 0.85
        elif b == 2:
            bga = 0.15
        else:
            print("Invalid !")
        pab = pa * bga
        print("Probability of both events ", pab)
    elif a == 2:
        pa = 0.8
        if b == 1:
            bga = 0.02
        elif b == 2:
            bga = 0.98
        else:
            print("Invalid !")
        pab = pa * bga
        print("Probability of both events ", pab)

a = int(input("Enter choice if sore throat is there: 1)yes 2)no:   "))
ba = int(input("Enter choice if tested: 1)positive 2)negative:   "))

print("probability of a and b",t1(a,ba))