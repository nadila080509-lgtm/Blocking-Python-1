import turtle

def save_as_jpg(canvas, fileName):
    canvas.postscript(file=fileName + ".eps")
    img = Image.open(fileName + ".eps")
    img.save(fileName + ".jpg", "JPEG")

def drawRectangle(ttl, x, y, width, height):
    """Draw a rectangle."""
    ttl.penup()
    ttl.goto(x, y)
    ttl.setheading(0)
    ttl.pendown()

    for i in range(2):
        ttl.forward(width)
        ttl.right(90)
        ttl.forward(height)
        ttl.right(90)

    ttl.penup()

def drawTriangle(ttl, x1, y1, x2, y2, x3, y3):
    ttl.penup()
    ttl.goto(x1, y1)
    ttl.pendown()
    ttl.goto(x2, y2)
    ttl.goto(x3, y3)
    ttl.goto(x1, y1)
    ttl.penup()

def fillTriangle(ttl, x1, y1, x2, y2, x3, y3, color):
    ttl.fillcolor(color)
    ttl.begin_fill()

    ttl.penup()
    ttl.goto(x1, y1)
    ttl.pendown()
    ttl.goto(x2, y2)
    ttl.goto(x3, y3)
    ttl.goto(x1, y1)

    ttl.end_fill()
    ttl.penup()

# Set up screen
turtle.setup(1500, 1000, 0, 0)

myBrown = "#d62e02"
myOrange = "#fd9855"
myWhite = "#ffffff"
myPink = "#d161a2"
myBlack = "#a20160"

Spoke = turtle.Turtle()
Spoke.speed(0)

# Draw flag outline
drawRectangle(Spoke, 0, 300, 600, 300)

# Draw colored triangles
fillTriangle(Spoke, 0, 0, 0, 300, 200, 300, myBrown)
fillTriangle(Spoke, 0, 0, 200, 300, 400, 300, myOrange)
fillTriangle(Spoke, 0, 0, 400, 300, 600, 300, myWhite)
fillTriangle(Spoke, 0, 0, 600, 300, 600, 150, myPink)
fillTriangle(Spoke, 0, 0, 600, 150, 600, 0, myBlack)

Spoke.hideturtle()

# Save image
canvas = turtle.getcanvas()
canvas.postscript(file="SeychellesFlag.eps")

# Convert EPS to JPG
img = Image.open("SeychellesFlag.eps")
img.save("SeychellesFlag.jpg", "JPEG")

turtle.done()