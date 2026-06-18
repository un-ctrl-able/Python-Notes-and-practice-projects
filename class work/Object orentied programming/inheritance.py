import datetime


class libraryItem:
    # self.title: STRING
    # self.authorArtist: STRING
    # self.itemID: INTEGER
    # self.onLoan: BOOLEAN
    # self.dueDate: DATE
    def __init__(self, t, pa, pi):
        self.__title = t
        self.__authorArtist = pa
        self.__itemID = pi
        self.__onLoan = False
        self.__dueDate = None


    def getTitle(self):
        return self.__title

    def getAuthorArtist(self):
        return self.__authorArtist

    def getItemID(self):
        return self.__itemID

    def getOnLoan(self):
        return self.__onLoan

    def getDueDate(self):
        return self.__dueDate


    def borrowing(self):
        self.__onLoan = True
        self.__dueDate = datetime.date.today() + datetime.timedelta(weeks=1)

    def returning(self):
        self.__onLoan = False
        self.__dueDate = None

    def printDetails(self):
        print("title = ", self.__title)
        print("aurther= ", self.__authorArtist)
        print("On Loan = ", self.__onLoan)
        print("Item ID = ", self.__itemID)
        print("Due DAte = ", self.__dueDate)


# class subclassName(baseclassName):
class book(libraryItem): #inherits from baseclass mentioned in brackets
    # self.__noOfPages = INTEGER
    # self.__isRequested = BOOLEAN
    # self.__noOfRequests = INTEGER
    def __init__(self, pT,  pA, pI, pNOP):
        libraryItem.__init__(self, pT,  pA, pI)
        self.__noOfPages = pNOP
        self.__isRequested = False
        self.__noOfRequests = 0

    def getNoOfPages(self):
        return self.__noOfPages
    def getIsRequested(self):
        return self.__isRequested
    def getNoOfRequests(self):
        return self.__noOfRequests

    def request(self):
        self.__isRequested = True
        self.__noOfRequests += 1

    # POLYMORPH
    def printDetails(self):
        libraryItem.printDetails(self)
        print("NO OF PAGES:", self.__noOfPages)
        print("IS REQUESTED:", self.__isRequested)
        print("NO OF REQUESTS", self.__noOfRequests)

myBook = book("HARRY POTTER", "JK ROWLING", 123, 500)
myBook.printDetails()
myBook.borrowing()
myBook.request()
myBook.printDetails()


class cd(libraryItem):
    def __init__(self, t, pa, pi, gen):
        libraryItem.__init__(self, t, pa, pi)
        self.__genre = gen

    def getGenre(self):
        return self.__genre

    def printDetails(self):
        libraryItem.printDetails(self)
        print("genre = ", self.__genre)


myCD = cd("andaze karam", "Havi", "76612", "Sufi")
myCD.printDetails()
myCD.borrowing()
myCD.printDetails()
