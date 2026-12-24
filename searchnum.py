a = [1, 23, 34, 1, 34, 45]
n=int(input("enter the number you want to search:"))
found=0
for i in range(len(a)):
    if a[i]==n:
        found=1
        break
if found == 1:
    print("Found")
else:
    print("Not Found") 


