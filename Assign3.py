#1.Printing numbers from 1 to 20 using a for loop.
for i in range(1, 21):
    print(i, end=" ")
    if i == 10:
        print()
#2.Sum of all even numbers from 1 to 50.
sum=0
for i in range(1,51):
    if i%2==0:
        sum=sum+i
print(sum)
#3.Printing the multiplication table of a number entered by the user.
n=int(input("Enter a number:"))
for i in range(1,11):
    print(f'{n} x {i} = {n*i}')
#4.Counting how many positive numbers are present in a list.
n=[10,-5,20,-8,30,0]
count=0
for i in n:
    if i > 0:
        count=count+1
print("positive numbers = ", count)
#5.Calculate the sum of all numeric digits present in a string.
n=input("Enter a input ")
sum =0
for i in n:
    if i.isdigit():
        sum = sum + int(i)
print("sum of digits = ", sum)
#6.Print numbers from 10 to 1 using a while loop.
i =10
while i>=1:
    print(i, end=" ")
    i=i-1
#7.Calculate the sum of digits of a given number.
i=int(input("Enter a numbers:"))
sum=0
while i>0:
    digit = i % 10
    sum=sum+digit
    i=i//10
print("Sum Of digits = ", sum)
#8.Count the total number of digits in a given number.
i=int(input("Enter a number : "))
count=0
while i>0:
    count = count + 1
    i = i //10
print("sum of digits :", count)
#9.Calculate the factorial of a number using a while loop.
n = int(input("Enter a number :"))
fact =1
while n>0:
    fact = fact*n
    n=n-1
print("Factorial = ", fact)
#10.Printing all odd numbers between 1 and a number entered by the user.
n=int(input("Enter a number :"))
i=1
while i<=n:
    if i % 2 ==1:
        print(i,end = " ")
    i=i+1
