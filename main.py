def fsb(n):
    count = 1
    while (n):
        if(n&1==1):

            break

        count += 1
        n >>= 1

    print("The position of setbit is",count)
n =int(input("Enter a number: "))
print(fsb(n))