def numberofbits(n):
    zero=0
    one=0

    while n:
        if (n & 1) == 1:
            one += 1
        else:
            zero += 1

        n >>= 1

    print("number of 1 bits:", one)
    print("number of 0 bits:", zero)
n=int(input("Enter a number: "))
numberofbits(n)
