import pygame


class ClickableSprite(pygame.sprite.Sprite):
    def __init__(self, image, x, y, callback):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.callback = callback
        self.visible = True
        
    def update(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONUP:
                if self.rect.collidepoint(event.pos):
                    self.callback()
# pygame setup
pygame.init()
screen = pygame.display.set_mode((0, 0),pygame.FULLSCREEN)
clock = pygame.time.Clock()
running = True
dt = 0


sprite = ClickableSprite(pygame.Surface((100, 100)), 50, 50, on_click)
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
 def on_click():
  sprite.visible = not sprite.visible
  pygame.mouse.get_pos()
  if on_click() == True:
   pygame.mouse.get_pos()    


    # fill the screen with a color to wipe away anything from last frame
    screen.fill("green")
    keys = pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        pygame.quit()

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60
screen = pygame.display.set_mode((400, 300))
pygame.quit()