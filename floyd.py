cycles=int(input("How many times:"))
num=1
for i in range(cycles+1):
    for j in range(i):
        print(num,end=" ")
        num=num+1
    print("")