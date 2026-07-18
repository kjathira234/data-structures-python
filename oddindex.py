arr = [8,7,3,4,5]
OISum = 0
EISum = 0
OVSum = 0
EVSum = 0
for i in range(0,len(arr),2):
    EISum = EISum + arr[i]
for i in range(1,len(arr),2):
    OISum = OISum + arr[i]
for num in arr:
    if num%2 == 0:
            EVSum =EVSum + num
    else:
        OVSum = OVSum +num
print("Odd index Sum:",OISum)
print("Even index sum:",EISum)  
print("Odd value sum:",OVSum)
print("Even value sum:",EVSum)   