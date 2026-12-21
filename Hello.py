s="Welcome to My World@1"
vow="aeiou"
temp=" "
for i, j in enumerate(s):
    if j in vow:
        temp+=str(i)
    elif j==" ":
        temp+="#"
    elif j.isdigit():
        temp+="0"
    else:
        temp+=j
print(temp)
print("hello")
