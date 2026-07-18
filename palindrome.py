str="malayalam"
ispalindrome = True
left =0
right =len(str)-1
while left<right:
    if str[left] != str[right]:
            ispalindrome =False
            break
    left += 1
    right -=1        
if ispalindrome:
    print("Given string is palindrome")
else:
    print("Given string is not palindrome")                