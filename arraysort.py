arr1=[34,87,99,33]
issorted = True
for i in range(len(arr1)-1):
    if arr1[i]>arr1[i+1]:
        issorted = False
        break
if issorted:
        print("Given array is sorted")
else:
        print("Given array is not sorted")        