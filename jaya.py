def calculator():
    def add(a,b):
        return a+b
    def sub(a,b):
        return a-b
    def mul(a,b):
        return a*b
    def div(a,b):
        if b == 0:
            return "Not Possible"
        return a/b
    while True:
        print("\n1.add")
        print("2. sub")
        print("3. mul")
        print("4. div")
        print("5. Exit")

        ch=input("choose:")

        if ch=='5':
            print("calculator closed")
            break

        a=float(input("enter first number:"))
        b=float(input("enter second number:"))

        if ch=='1':
            print("Result=",add(a,b))

        elif ch=='2':
            print("Result=",sub(a,b))
        elif ch=='3':
            print("result=",mul(a,b))
        elif ch=='4':
            print("result=",div(a,b))
        else:
            print("Invalid Choice")
calculator()      








