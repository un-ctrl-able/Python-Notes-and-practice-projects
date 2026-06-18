# TASK 40: Take 3 strings as parameters and return camel case concatenated string
# # EXAMPLE: computer, science, pakistan
# # RETURN: computerSciencePakistan


def camelcase (str1, str2, str3):
        str2 = str2.capitalize()
        str3 =  str3.capitalize()
        return str1+str2+str3

print (camelcase("hello","brothers","sister"))



