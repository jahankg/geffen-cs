import random

asd = 10000000

data = [random.randint(0, 3) for _ in range(asd)]

w=0

for i in range(0,len(data), 4):
    chunk = data[i:i+4]
    if chunk[0] == chunk[1] == chunk[2] == chunk[3]:
        w+=1

print(w/asd)