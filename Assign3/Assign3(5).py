n=input("Enter a input ")
sum =0
for i in n:
    if i.isdigit():
        sum = sum + int(i)
print("sum of digits = ", sum)