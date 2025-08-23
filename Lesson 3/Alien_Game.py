import pgzrun
from random import randint

WIDTH = 500
HEIGHT = 500
TITLE = "Alien Game"

message = ""

#An Actor is a built - in function to make spirites like in Scratch
alien = Actor("alien")

def draw():
    screen.clear()
    screen.fill((128, 0, 0)) # Dark red background
    alien.draw()  # Draw the alien actor
    screen.draw.text(message, (250, 10), color="white", fontsize=30)

def place_alien():
    alien.x = randint(50, WIDTH - 50)
    alien.y = randint(50, HEIGHT - 50)

def on_mouse_down(pos):
    global message
    if alien.collidepoint(pos): # Check if the mouse click is on the alien
        message = "Good Shot!"
        place_alien()
    else:
        message = "Bad Shot"

place_alien()  # Place the alien at a random position when the game starts

pgzrun.go()  # Start the game loop
