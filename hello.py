name=input("enter you name: ")
num=int(input("enter number to find cube root: "))

def main():
    hello(name)
    cube(num)
    print(f"the cube root of {num} is {cube(num)}")
        






















def hello(whome):
    print("my name is" , whome)

def cube(n):
    return n*n*n
    

main()