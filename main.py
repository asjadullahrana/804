num = int(input("enter number to be checked :"))
flag = True
if num > 1 :
    for i in range(2 , num):
        if (num % i) == 0:
            flag = False
            break
if flag==False:
    print(num, "is not a prime")
else :
    print(num ,  "is a prime number")