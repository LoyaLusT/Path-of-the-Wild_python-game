import pygame

screen = pygame.display.set_mode((640, 360), pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
running = True
game_state = 'game'

colors = {
    'good' : (136, 210, 114),
    'bad' : None,
    'important' : None,
    'focus' : None
}