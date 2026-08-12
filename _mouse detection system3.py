#Platformer demo for Yr11
#Juergen Lier
#Version 1_1
#June 2025
#TODO: Create the main window (done)
#Add a sprite to move around

# Import the pygame library to use it
import pygame
pygame.init()

#Setting the size of the display window
win = pygame.display.set_mode((0, 0),pygame.FULLSCREEN)

# Set the caption/title for the game
pygame.display.set_caption("Demo platformer")

# Set the co-ordinates of where the sprite will appear
x = 50
y = 50

# Width and height of sprite
width = 20
height = 30

# Set the velocity to control speed of sprite
vel = 10

# Game loop starts
done  = True
while done:
    pygame.time.delay(60) #Setting the clock speed

    # Quit the game when the window gets closed
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
           done = False

    # Movement code
    # Moves character for as long as the key gets held down in whatever direction I choose
    # Set up a list to do this.
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= vel

    elif keys[pygame.K_RIGHT]:
        x += vel

    elif keys[pygame.K_UP]:
        y -= vel
    
    elif keys[pygame.K_DOWN]:
        y += vel

    elif keys[pygame.K_ESCAPE]:
        done = False



   


    

    # Draw over the rectangle to cover up its tracks
    win.fill((0,0,0)) # Setting the background color as black
    
    # Draw the rectangle which will represent the character in game
    # win = window drawn on, RGB values, rect with x y width height
    pygame.draw.rect(win,(100,0,100),(x,y,width,height))

    # Update the screen, otherwise nothing will draw
    pygame.display.update()

pygame.quit() # Quit the game when the loop ends
exit() # Exit the program
