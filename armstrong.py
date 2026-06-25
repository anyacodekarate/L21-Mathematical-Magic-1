number=int(input("Enter your number:"))
digits=len(str(number))
sum=0
original=number
while number>0:
    digit=number%10
    number=number//10
    sum=sum+digit**digits

if original==sum:
    print(original,"is and armstrong number")
else:
    print(original,"is not armstrong number")