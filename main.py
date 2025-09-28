# Final Project
# CS 111, Reckinger
# The program will be a mini gallary, the user can change which image they are viewing by pressing left/right, and go between the color and black/white images with up/down. The images themselves are ASCII recreations of images that are generated in real time. The ASCII recreations are made by taking the brightness of every 8th pixel and placing the appropriate ASCII value in that spot, then surrounding it in a border and instructions.

# sources: http://paulbourke.net/dataformats/asciiart/ was where I got the ASCII density order from

# Every 3.65714285714 "brightness" is equivilant to one step up on the ASCII density

# After redering enough images the program will crash without error, simply saying "Terminated" in the terminal, this makes me think that it is a memory issue.

# I talked with TAs and Professor Reckinger it seems to be a codio issue, the code side of stuff is good :) and it should work as long as you don't go between the images too many times

# There will be visual glitches if you switch before it's done rendering each image

# MUST TAKE 750 x 750 IMAGE

import turtle
from PIL import Image

#  TODO Need to get images for the program to use

#  TODO adjust the frame and other words on screen to be dynamic and adapt to image size!!!

photo_num = 0  # global to track the photo being displayed
color = False  # global used to toggle between color and b/w images
stop_repeat = 0  # global so pressing up when already on color images won't re-render the image
# (same for b/w and pressing down)
completion = 0  # global to track how many of the images have been viewed


def title_screen():  # creates a title screen

    s.bgcolor("white")
    t.color("black")

    t.goto(0, 80)
    t.write("~" * 23, False, "center", ("Arial", 12, "bold"))

    t.goto(-190, 43)
    t.write("{", False, "center", ("Arial", 28, "bold"))

    t.goto(0, 50)
    t.write("Welcome to the Gallery", False, "center", ("Arial", 18, "bold"))

    t.goto(0, 30)
    t.write("~" * 23, False, "center", ("Arial", 12, "bold"))

    t.goto(190, 43)
    t.write("}", False, "center", ("Arial", 28, "bold"))

    t.goto(0, 0)
    t.write("You will enter shortly", False, "center")


def get_img_data():  # uses the globals photo_num and color to open the appropriate image, returning it as img along
    # with its width and height
    global photo_num
    global color

    if color:
        img = Image.open("photoc" + str(photo_num) + ".jpg")
    else:
        img = Image.open("photo" + str(photo_num) + ".jpg")

    width, height = img.size

    s.screensize(600, 1200)

    return img, width, height


def pixel_shape(brightness):  # gets the appropriate ASCII value for a pixel

    #ordered_ascii = [" ", ".", "\'", "\`", "^", "\"", ",", ":", ";", "I", "l", "!", "i", ">", "<", "~", "+", "_", "-",
    #                 "?", "]", "[", "}", "{", "1", ")", "(", "|", "\\", "/", "t", "f", "j", "r", "x", "n", "u", "v",
    #                 "c", "z", "X", "Y", "U", "J", "C", "L", "Q", "0", "O", "Z", "m", "w", "q", "p", "d", "b", "k", "h",
    #                 "a", "o", "*", "#", "M", "W", "&", "8", "%", "B", "@", "$"]

    #scaled_brightness = int(brightness / 3.66)  # converts the x/255 value to x/70 for ASCII conversion
    #character = str(ordered_ascii[69 - scaled_brightness])

    # ordered_ascii = [" ", ".", ":", "+", "x", "X", "0", "$"]
    # scaled_brightness = int(brightness / 32)
    # character = str(ordered_ascii[7 - scaled_brightness])

    ordered_ascii = [" ", ".", "^", ":", "l", "<", "+", "?",  "C", "G", "W", "#", "&", "%", "@", "$"]
    scaled_brightness = int(brightness / 16)
    character = str(ordered_ascii[15 - scaled_brightness])

    return character


def draw_boarder():  # draws a boarder around the image

    t.clear()

    t.goto(0, 400)
    t.write("O" + "~" * 29 + "O", False, "center", ("Arial", 35, "bold"))  # the top boarder

    for num in range(23):  # the right boarder
        if num % 2 == 0:
            t.goto(405, 370 - num * 35)
            t.write("(", False, "center", ("Arial", 26, "bold"))
        else:
            t.goto(410, 370 - num * 35)
            t.write(")", False, "center", ("Arial", 26, "bold"))

    for num in range(23):  # the left boarder
        if num % 2 == 0:
            t.goto(-405, 370 - num * 35)
            t.write(")", False, "center", ("Arial", 26, "bold"))
        else:
            t.goto(-410, 370 - num * 35)
            t.write("(", False, "center", ("Arial", 26, "bold"))

    t.goto(0, -450)
    t.write("O" + "~" * 29 + "O", False, "center", ("Arial", 35, "bold"))  # the bottom boarder


def draw_img(img, width, height):  # draws the image as well as displaying info about when it's done rendering,
    # which image it is,and how to go to other images
    global photo_num
    global color

    for row in range(0, height, 8):
        for col in range(0, width, 8):

            t.goto(int((col - int(width / 2))), int((-row + int(height / 2))))

            p = img.getpixel((col, row))
            r, g, b = p[0], p[1], p[2]

            if color:
                t.color(r, g, b)

            brightness = int((r + b + g) / 3)

            character = pixel_shape(brightness)
            t.write(character)

    t.color("white")
    
    cv = turtle.getcanvas()
    cv.postscript(file="myImage.ps", colormode='color')
    psimage=Image.open('myImage.ps')
    psimage.save('myImage.png')
    # t.goto(0, 350)
    # t.write("Done Rendering", False, "center", ("Arial", 20, "bold"))  # lets the user know when the render is Done

    # t.goto(0, 330)

    # if color:  # shows which photo the user is on
        # t.write(str(photo_num + 1) + "/2 color", False, "center", ("Arial", 12, "bold"))

    # else:
        # t.write(str(photo_num + 1) + "/4 b/w", False, "center", ("Arial", 12, "bold"))

    # t.goto(0, -400)
    # t.write("→ next image\t↑ for color\n← previous image\t↓ for b/w", False, "center",
            # ("Arial", 12, "bold"))  # gives input instructions


def enter_gallery():  # used to move on from the title screen
    global completion

    t.clear()

    completion += 1

    # draw_boarder()
    img, width, height = get_img_data()
    draw_img(img, width, height)


def left_hit():  # goes to the previous image, re-rendering the image and updating appropriate trackers
    global photo_num
    global completion

    check_completion()

    if 0 < photo_num < 5:
        photo_num -= 1
        completion -= 1

        # draw_boarder()
        img, width, height = get_img_data()
        draw_img(img, width, height)


def right_hit():  # goes to the next image, re-rendering the image and updating appropriate trackers
    global photo_num
    global color
    global completion

    check_completion()

    if color:
        num_photos = 2
    else:
        num_photos = 3

    if photo_num < num_photos:
        photo_num += 1
        completion += 1

        # draw_boarder()
        img, width, height = get_img_data()
        draw_img(img, width, height)


def up_hit():  # toggles to the color images
    global photo_num
    global color
    global stop_repeat
    global completion

    check_completion()

    if stop_repeat == 0:
        color = True
        photo_num = 0
        stop_repeat = 1
        completion += 1

        # draw_boarder()
        img, width, height = get_img_data()
        draw_img(img, width, height)


def down_hit():  # toggles to the b/w images
    global photo_num
    global color
    global stop_repeat
    global completion

    check_completion()

    if stop_repeat == 1:
        color = False
        photo_num = 0
        stop_repeat = 0
        completion -= 1

        # draw_boarder()
        img, width, height = get_img_data()
        draw_img(img, width, height)


def check_completion():  # checks if the user has visited all the images, then showing an end screen and closing the
    # turtle window after a delay
    global photo_num
    global stop_repeat
    global completion

    if completion > 5:
        photo_num = 6
        stop_repeat = 2

        t.clear()

        t.goto(0, 0)
        t.write("You have viewed the whole gallery.", False, "center", ("Arial", 20, "bold"))
        t.goto(0, -30)
        t.write("Thanks for visiting!", False, "center", ("Arial", 20, "bold"))

        s.ontimer(exit, 3000)


def exit():  # used to exit on a delay
    s.bye()


t = turtle.Turtle()
t.shape("circle")
t.speed(0)
t.penup()
t.hideturtle()
s = t.getscreen()
s.bgcolor("white")
s.colormode(255)
s.tracer(100)  # regardless of how high I set this to it shows the "scan lines", probably a codio limitation, this also
# seems like a memory issue because it slows down at the end of each image

title_screen()
s.ontimer(enter_gallery, 1000)

s.onkey(left_hit, "Left")
s.onkey(right_hit, "Right")
s.onkey(up_hit, "Up")
s.onkey(down_hit, "Down")

s.listen()

turtle.mainloop()
