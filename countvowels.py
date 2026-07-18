str="India"
vowels="aeiouAEIOU"
vcount=0
ccount=0
for ch in str:
    if ch.isalpha():
        if ch in vowels:
            vcount +=1
        else:
            ccount+=1
print("no of vowels:",vcount)
print("no of consonants in string:",ccount)                