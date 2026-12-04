i=int(input("Enter a numbers:"))
sum=0
while i>0:
    digit = i % 10
    sum=sum+digit
    i=i//10
print("Sum Of digits = ", sum)