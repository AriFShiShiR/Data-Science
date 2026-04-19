def cal_sum(a,b,):
    sum = a+b
    print(sum)
    return sum

cal_sum(53,78)

def cal_sub(x,y,):
    return x-y

sub=cal_sub(53,78)
print(sub)


def even_odd(x):
    if x%2==0:
        print("The number is even")
    else:
        print("The number is odd")

num=int(input("enter the number"))
even_odd(num)

def factorial (n):
    fact =1
    for i in range(1,n+1):
        fact *=i
    print(fact)

factorial(5)

#recursive function
print("Recurtion:")

def show(n):
    if (n==0):
        return
    print(n)
    show(n-1)

show(5)

#factorial using recurtion

def factorial(n):
    if (n==1 or n==0):
        return 1
    return factorial(n-1)*n

print(factorial(5))