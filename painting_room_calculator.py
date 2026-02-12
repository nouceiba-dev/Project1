# This project is for Paying the painter
str_lenght = input("Please enter lenght :\n")
str_width = input("Please enter width :\n")

#Convert type:
lenght = float(str_lenght)
width = float(str_width)

#Calculate the room area by multiplying the lenght by width
area = lenght * width
str_area = str(area)
print( "The totlal area is:" + str_area )