number=int(input("ENTER YOUR NUMBER"))
print("the factors of this number are")
for i in range(1,number+1):
    if number%i==0:
        print(i)