from operator import truth

def validate_password(Pass: str) -> bool:
    """
    FUNCTION (Pass - string)
    RETURNS BOOLEAN.

    This function validates a password string based on the following criteria:
    - At least 3 digits (numeric characters)
    - At least 2 lowercase letters
    - At least 1 uppercase letter
    - No invalid (non-alphanumeric) characters
    """

    # DECLARE Lcount, numicount, Ucount, invalid: INT
    Lcount = 0      # Lowercase count
    Ucount = 0      # Uppercase count
    numcount = 0    # Numeric count
    invalid = 0     # Invalid character count
    # FOR Count TO LENGTH (Pass)
    for count in range(len(Pass)):
        this_char = Pass[count]  # thischar MID (Pass, count, 1)

        # CASE OF this char
        if this_char.isdigit():
            # ISNUM (this Char)=TRUE: numcount +1
            numcount += 1
        elif this_char.isupper():
            # ASC(this char) >= 65 AND <= 90: Ucount += 1
            Ucount += 1
        elif this_char.islower():
            # ASC(this char) >= 97 AND <= 122: Lcount += 1
            Lcount += 1
        else:
            # OTHERWISE: invalid += 1
            invalid += 1

    # IF numcount > 2 AND Lcount > 1 AND Ucount > 0 AND invalid == 0 THEN valid = True
    if numcount > 2 and Lcount > 1 and Ucount > 0 and invalid == 0:
        valid = True
    else:
        valid = False

    # RETURN valid
    return valid

if validate_password():
    print("Password is valid")
else:
    print("Password is not valid")

validate_password(tayyaba92)
