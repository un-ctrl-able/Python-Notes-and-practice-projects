# car => Vehicle ID. registration. dateofRegistration, enginesize, purchaseprize,
# PRIVATE => __attributeName
# constructor => __init__()
# self => used to refer to the calling object\
# self.attributeName
# self.methodName



class car:
    # self.__vehicleID :STRING
    # self.__registration : STRING
    # self.__dateOfRegistration : DATE
    # self.__engineSize : INTEGER
    # self.__purchasePrice :REAL
    # self.__purchasePrice = 0.0
    def __init__(self, vid, es):
        self.__vehicleID = vid
        self.__registration = None
        self.__dateOfRegistration = None
        self.__engineSize = es
        self.__purchasePrice = 0.0

    def setRegistration(self, pREG):
        self.__registration = pREG

    def setDateOfRegistration(self, pDOR):
        self.__dateOfRegistration = pDOR

    def setPurchasePrice(self, pPPrice):
        self.__purchasePrice = pPPrice

    def getVehicleID(self):
        return self.__vehicleID

    def getRegistration(self):
        return self.__registration

    def getDateOfRegistration(self):
        return self.__dateOfRegistration

    def getEngineSize(self):
      return self.__engineSize

    def getPurchasePrice(self):
       return self.__purchasePrice

#objectname = classname(constructor parameters)
myCar = car("ABC123", 2000)
print(myCar.getVehicleID())
myCar.setPurchasePrice(18)
print(myCar.getPurchasePrice())