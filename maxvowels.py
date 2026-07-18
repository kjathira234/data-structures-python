s="physics"
k=3
vowels="aeiou"
maximum =0
for i in range(len(s)-k+1):
    count = 0
    for j in range(i,i+k):
        if s[j] in vowels:
            count +=1
    if count>maximum:
        maximum=count
print("Maximum vowels=",maximum)        