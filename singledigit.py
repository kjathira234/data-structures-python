n=int(input("enter a number to convert single digit:"))
temp = n
sum = 0
while temp >9:
    sum = 0
    while temp>0:
        rem = temp%10
        sum = sum + rem
        temp //= 10
    temp = sum
print("Single digit number:",temp)        

