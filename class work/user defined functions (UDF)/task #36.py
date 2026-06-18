# make a func that takes a string and output string with returned vowels
# eg icecream ==> acecreim



def reversedVowels(inString):
    #icetrean
    vowels = "aeiou"
    revVowStr = ""
    for thisChar in inString:
        if thisChar in vowels:
            revVowStr = thisChar + revVowStr #neci
    revString = ""
    pos = 0 # 0, 1, 2
    for thisChar in inString:
        #ace
        if thisChar in vowels:
            revString += revVowStr[pos]
            pos += 1
        else:
            revString += thisChar
    return revString

print(reversedVowels("niggesh Patenkar"))
