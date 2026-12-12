import numpy as np

ds = int(input("Enter number of sides on the dice(6/12): "))
d = range(1,ds+1)

nr = int(input("Enter number of rolls: "))

r = np.random.choice(ds,size = nr,replace=True)

print(r)
