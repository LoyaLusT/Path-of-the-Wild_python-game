import pygame, sys
from Settings import *
from Classes import *

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Cafe')


    def update(self):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.exit()

            delta_time = clock.tick(60) / 1000

            if game_state == 'game':
                player.move(delta_time)
            elif game_state == 'pause':
                pass

            pygame.display.update()
            pygame.display.flip()


    def draw(self):
        pygame.display.get_surface().fill('gray 20')
        if game_state == 'game':
            player.draw()
        elif game_state == 'pause':
            pass


    def run(self):
        while running:
            self.update()
            self.draw()


    def exit(self):
        running = False
        pygame.quit()
        sys.exit()



if __name__ == '__main__':
    game = Game()
    game.run()