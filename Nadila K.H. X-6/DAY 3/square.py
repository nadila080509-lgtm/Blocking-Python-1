import turtle

def drawSquare(ttl, x, y, length):
    ttl.penup()  # angkat pena
    ttl.goto(x, y)  # pindah ke posisi awal
    ttl.setheading(0)  # hadap ke kanan/timur
    ttl.pendown()  # turunin pena

    for count in range(4):  # gambar 4 sisi
        ttl.forward(length)  # maju sepanjang length
        ttl.right(90)  # belok kanan 90 derajat

    ttl.penup()  # angkat pena lagi

bob = turtle.Turtle()  # nama turtlenya Bob
bob.speed(10)  # kecepatan 10 = paling cepat
bob.pensize(3)  # tebal garis 3 pixel

drawSquare(bob, 0, 0, 100)  # gambar kotak di (0,0) ukuran 100

turtle.done()  # biar jendelanya nggak langsung nutup