# TASK 46: Use the arrays from TASK 45 and output highest and lowest marks
# of each subject, average scores for each student, average marks for each subject
# & average marks for the class

mathmarks= [int(input("input math marks ")) for i in range(10)]
compmarks= [int(input("input computer science marks ")) for j in range(10)]
phymarks= [int(input("input physics marks ")) for k in range(10)]

totalmath =0
highest = 0
for i in range(1,10):
    totalmath = totalmath + mathmarks[i]
    if mathmarks[i]> mathmarks[highest]:
        highest = i
print ("highest marks in maths are ", mathmarks[highest])

totalcomp = 0
highest = 0
for i in range(1,10):
    totalcomp = totalcomp +compmarks[i]
    if compmarks[i] > compmarks[highest]:
        highest = i
print ("highest marks in computer are ", compmarks[highest])

totalphy = 0
highest = 0
for i in range(1,10):
    totalphy= totalphy + phymarks[i]
    if phymarks[i]> phymarks[highest]:
        highest = i
print ("highest marks in physics are ", phymarks[highest])

for count in range (0,10):
    print("the avg marks of student", count+1 ,"are", (mathmarks[count]+compmarks[count]+phymarks[count])/3)


print ("avg math marks are ", totalmath/10)
print ("avg computer marks are ", totalcomp/10)
print ("avg physics marks are ", totalphy/10)

print ("avg class marks = ", (totalmath+ totalcomp + totalphy)/30)