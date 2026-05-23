n = int(input("Enter the number of times you want to print the fibonacci series: "))
a = 0
b = 1
for i in range(n):
     print(a,end=" ")
     a,b = b,a+b