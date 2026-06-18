# ask user for size and symbol and output
# a pyramid


size = int(input("enter the size "))
symbol = str(input("enter the symbol "))
for count in range(1,size+1):
   for i in range(size,0,-2):
       print("e", end="")
       next(i)

   print(symbol)

