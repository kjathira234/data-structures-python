arr = [6,7,6,9]
sum = 0
min = arr[0]
max = arr[0]
max = arr[0]
for num in arr:
    sum = sum + num
for i in range(1,len(arr)):
    if arr[i]<min:
        min = arr[i]
    if arr[i]>max:
        min = arr[i]
print("sum of all elemnts in arr:",sum)
print('Maximun elments in arr:',max)
print("minimmum elemnts in arr:",min)