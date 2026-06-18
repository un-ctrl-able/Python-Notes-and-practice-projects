# Create a function that takes a sentence as a parameter and outputs the length of the last word

thischar = "w"
def LastwordLENGTH (thisStr):
    thischar = "w"
    while thischar != " ":
        thischar= thisStr[len(thisStr) , len(thisStr)-1]
        count= count+1

    return count

print(LastwordLENGTH("i love PAKISTAN!!! grapeeee"))