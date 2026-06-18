

  #Runtime errors are called exception
  #They crash the program when an illegal statement is executed

  #ValueError
  #ZeroDivisionError
  #TypeError
  #IOError: when a file can not open
  #EOFError
  #ImportError: when python can not file a library/module

try:
     num1 = int(input("Enter a number: "))
     num2 = int(input("Enter another number: "))
     ans = num1 / num2
     print(ans)
#runs the statements when there is an error in any line of the try block
except ValueError:
     print("Error")
except ZeroDivisionError:
     print("Zero div error")
