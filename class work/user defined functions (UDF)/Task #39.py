# take 2 string parameters and output the largest substring
# eg racecar, carracer ==> race


def subStr (str1,str2):
    found = False
    outstr = ""
    for count in range (0, len(str1)+1):
        bufferStr = ""
        thisChar = str1[count]
        tries = 0
        while found == False and tries < len(str2) :
            for i in range (0, len(str2)):
                tries = tries + 1
                if str2[i] == thisChar:
                    bufferStr = bufferStr + thisChar
                    found = True
        for foundloop in range(count,len(str1)+1):
                       while match == True:
                            if str1[foundloop] == str2[i]:
                                bufferStr = bufferStr + thisChar
                                if len(bufferStr) > len(outstr):
                                    outstr = bufferStr
                            else:
                                match = False
    return outstr

common = subStr("Whelloee", "hello")
print(common)




...................................... Google ai code .................................................................






def subStr(str1, str2):
    """
    Finds and returns the longest common substring between two strings.
    """
    longest_substring = ""
    # Iterate through all possible starting positions in str1
    for i in range(len(str1)):
        # Iterate through all possible ending positions for the substring starting at i
        for j in range(i + 1, len(str1) + 1):
            substring = str1[i:j]
            # Check if this specific substring exists in str2
            if substring in str2:
                # If it's longer than the current longest, update
                if len(substring) > len(longest_substring):
                    longest_substring = substring
            else:
                # Optimization: if the current growing substring is not in str2,
                # any longer substring starting at index 'i' also won't be, so break the inner loop.
                break

    return longest_substring

# Example usage:
common1 = subStr("racecar", "carracer")
print(f"'racecar', 'carracer' ==> '{common1}'") # Output: 'race' or 'carr' (both are valid longest common substrings)

common2 = subStr("Whelloee", "hello")
print(f"'Whelloee', 'hello' ==> '{common2}'") # Output: 'hello'

common3 = subStr("programming", "applied_programming")
print(f"'programming', 'applied_programming' ==> '{common3}'") # Output: 'programming'
