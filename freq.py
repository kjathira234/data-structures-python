string=input("Enter a string")
visited = ""
for i in string:
    if i not in visited:
        count = 0

        for j in string:
            if i==j:
                count+=1
        print(i,"=",count)
        visited +=i   