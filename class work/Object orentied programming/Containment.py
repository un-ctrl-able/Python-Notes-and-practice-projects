# course = lesson and assesment, title students

# lesson =  title , duration, lab

#  assesment = title,  max marks

class lesson :
    # self.__lessonTitle :STRING
    # self.__durationMin : Integer
    # self.__requiresLab : BOOLEAN
    def __init__(self, pLT, pDM, pRL):
        self.__lessonTitle =pLT
        self.__durationMin =pDM
        self.__requiresLab  = pRL


    def printLessonDetails(self):
        print("lesson Title:", self.__lessonTitle)
        print("duration in mins:", self.__durationMin)
        print("requires Lab:", self.__requiresLab)


class assessment:
    # self.__assessmentTitle = pAT
    # self.__maxMarks = pMM

    def __init__(self, pAT, pMM):
        self.__assessmentTitle = pAT
        self.__maxMarks = pMM

    def printAssessmentDetails(self):
        print("assessment Title:", self.__assessmentTitle)
        print("maxMarks:", self.__maxMarks)
    
    
class course:
    # self.__courseTitle :STRING
    # self.__maxStudents : INTEGER
    # self.__numberOfLessons :INTEGER 
    # self.__courseLesson : ARRAY OF LESSON
    # self.__courseAssessment : ASSESSMENT

    def __init__(self, pCT, pMS):
            self.__courseTitle = pCT
            self.__maxStudents = pMS
            self.__numberOfLessons = 0
            self.__courseLesson = []
            self.__courseAssessment = assessment
        
    def addLesson(self, pLT, pDM, pRL):
        self.__courseLesson.append(lesson(pLT, pDM, pRL))
        self.__numberOfLessons +=1
    
    def addAssessment(self, pAT, pMM):
        self.__courseAssessment = assessment(pAT,pMM)
    
    def printCoursedetails(self):
        print("course title : ", self.__courseTitle)
        print("Max students : ", self.__maxStudents)
        print("number Of Lessons : ", self.__numberOfLessons)
        print("Lesson details: ")
        for obj in self.__courseLesson:
            print( obj.printLessonDetails())
        print("assessment details ; ")
        self.__courseAssessment.printAssessmentDetails()

myCourse = course("Computer Science", 65)
myCourse.addLesson("Hardware", 150, False)
myCourse.addLesson("OOP", 200, True)
myCourse.addAssessment("Mock", 75)
myCourse.printCoursedetails()
                                            

        
        