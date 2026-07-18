str="banana"
freq={}
for ch in str:
    if ch in freq:
        freq[ch]+=1
    else:
        freq[ch]=1
print(freq)
for key in freq:
    print(key,"-",freq[key])