import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((800,400))
pygame.display.set_caption("Minigame")
Clock = pygame.time.Clock()

sky_surface = pygame.image.load("graphics/Sky.jpg")
ground_surface = pygame.image.load("graphics/ground.jpg")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    screen.blit(sky_surface, (150,40))
    screen.blit(ground_surface, (150,300))
    pygame.display.update()
    Clock.tick(60)
