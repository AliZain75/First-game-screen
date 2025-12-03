import pygame
pygame.init()
width, height = 500, 500
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("My first game screen")
background_colour = (58, 58, 58)
image = pygame.image.load("your_image.png") 
image = pygame.transform.scale(image, (300, 300))
image_rect = image.get_rect(center=(width // 2, height // 2))
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(background_colour)
    screen.blit(image, image_rect)
    pygame.display.update()
pygame.quit()
