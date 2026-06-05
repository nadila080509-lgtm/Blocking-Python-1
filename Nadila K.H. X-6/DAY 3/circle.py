import turtle

def tangentCircles(ttl):
    """Gambar 10 lingkaran tangent"""
    r = 10  # radius awal
    for i in range(1, 11):
        ttl.circle(r * i)

def concentricCircles(ttl):
    """Gambar 10 lingkaran konsentris"""
    r = 10  # radius awal
    
    for i in range(1, 11):
        ttl.penup()                    # angkat pena
        ttl.goto(0, -r * i)            # pindah ke bawah, jadi pusatnya sama
        ttl.pendown()                  # turunin pena
        ttl.circle(r * i)              # gambar lingkaran

ben = turtle.Turtle()
ben.speed(0)
ben.pensize(2)

ben.penup()
ben.goto(0, 150)      # naik ke atas buat lingkaran tangent
ben.pendown()
ben.pencolor("Blue")
tangentCircles(ben)

ben.penup()
ben.goto(0, -150)     # turun ke bawah buat lingkaran konsentris
ben.pendown()
ben.pencolor("Red")
concentricCircles(ben)

turtle.done()