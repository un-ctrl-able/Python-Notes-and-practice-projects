# records in python are classes without methods where attributes are public
from fileinput import close
from os import write


class carRecord:
    # self.vehicleID STRING
    # self.registration STRING
    # self.dateOfRegistration DATE
    # self.engineSize INTEGER
    # self.purchasePrice REAL
    def __init__(self):
        self.vehicleID = ""
        self.registration = ""
        self.dateOfRegistration = ""
        self.engineSize = 0
        self.purchasePrice = 0.0
myCar = carRecord()
myCar.vehicleID = "abc224"
myCar.registration = "XTY"
print(myCar.vehicleID,myCar.registration)

carArr = [carRecord() for i in range(10)]
for i in range(10):
    carArr[i].engineSize = (i + 1) * 300
    print(carArr[i].engineSize)

#binary files => wb, rb, rb+
#
# pickle.dump(object, file) ==> writei
# pickle.load(file
# ) ==> read
import pickle
fileHandle = open("carFile.dat", "wb") # wb = write binary
for i in range (10):
    pickle.dump(carArr[i], fileHandle)
fileHandle.close()

readfile = open("carFile.dat", "rb")
moreLines = True
readcar = []

while moreLines:
    try:
        readcar.append(pickle.load(readfile))
    except EOFError:
        moreLines= False
readfile.close()

