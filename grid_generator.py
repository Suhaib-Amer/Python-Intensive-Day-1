matrix=[
    ["-","-","-"],
    ["-","-","-"],
    ["-","-","-"]
]
try:
    while True:
        operation=input(("""1.If you want to change access an element from the matrix
2.Quit\n"""))
        if(operation=="2"):
            break
    
        elif(operation=="1"):
            row=int(input("Enter the row you want to access\n"))
            column=int(input("Enter the column you want to access\n"))

            matrix[row][column]="X"
    
    for item in matrix:
        for element in item:
            print(element,end=" ")
        print(" ")



except ValueError:
    print("Invalid value entered")
    

