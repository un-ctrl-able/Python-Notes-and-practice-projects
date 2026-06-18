
# TASK 52: For an image for 5 x 5 pixels where each pixel stores color code between
# 0 - 255. Create a function that takes array and the percentage increase of colour
# increase the colour of all pixels




def incColor(pic, percentage):
    for i in range(1,5):
        for j in range(1, 5):
            temp = (pic[i][j] + (pic[i][j]/100)*percentage)
            if temp> 255:
                temp = 255
    pic[i][j] = round(temp,0)
    return pic
