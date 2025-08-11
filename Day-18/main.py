from random import choice
import turtle as t
import random
import colorgram

# colours = colorgram.extract("image.jpg", 30)
# item = colours[0]
# print(item)
# for num in range(30):
#     item = colours[num]
#     rgb = item.rgb
#     r = rgb.r
#     g = rgb.g
#     b = rgb.b
#     color_list.append((r, g, b))
# print(color_list)

color_list = [(11, 42, 71), (184, 67, 17), (42, 90, 133), (237, 144, 48), (144, 30, 9), (61, 32, 46), (73, 15, 5), (31, 62, 105), (106, 70, 83), (233, 128, 12), (94, 45, 58), (88, 168, 217), (250, 209, 92), (230, 95, 34), (182, 235, 249), (109, 228, 248), (210, 250, 247), (57, 132, 208), (147, 160, 154), (20, 75, 103), (63, 147, 184), (157, 137, 144), (4, 7, 5), (108, 116, 113), (117, 57, 4), (140, 229, 223), (148, 114, 121), (243, 171, 151)]

tim = t.Turtle()
t.colormode(255)

def random_color():
    colors_used = random.choice(color_list)
    r = colors_used[0]
    g = colors_used[1]
    b = colors_used[2]
    color = (r,g,b)
    return color
random_color()

my_tuple = (random_color())
num = 3

# for moves in range(8):
#     for go in range(num):
#         angle = 360 / num
#         tim.forward(100)
#         tim.right(angle)
#     num += 1
#     tim.color(random.choice(colors))
# speed 0 is the fastest speed,
tim.speed(0)
tim.penup()
tim.setx(-300)
tim.sety(-200)
position = tim.pos()
start_x = position[0]
start_y = position[1]
print(position)
tim.pendown()
# Change this to give more rows of dots
num_rows = 10
# Change this to set more dots in each line for the for look
num_dots_in_row = 10
for row in range(num_rows):
    for movement in range(num_dots_in_row):
        color_picked = tim.color(random_color())
#Alternative way to draw the dots using the .dot() function.
        #tim.dot(20, random.choice(color_list))
# Begin fill and end fill must be called or only the last dot will be shown.
        tim.begin_fill()
        tim.circle(10)
        tim.end_fill()
        tim.penup()
        tim.forward(50)
        tim.pendown()
    # Set the turtle back to the starting x, but bring it up a level each time.
    start_y += 50
    tim.teleport(start_x, start_y)



# for move in range(50):
#     angle_chance = [0, 90, 180, 270]
#     tim.setheading(random.choice(angle_chance))
#     tim.forward(50)
#     tim.color(random_color())
#
# for move in range(36):
#     tim.circle(50)
#     tim.right(10)
#     tim.color(random_color())
#
screen = t.Screen()
screen.exitonclick()