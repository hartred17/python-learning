import sys

import pygame


class Keyboard:
    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((1600, 900))
        pygame.display.set_caption("Keyboard 12.5")

    def run_game(self):
        while True:
            self._check_events()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                print(event.key)

    def _update_screen(self):
        pygame.display.flip()


if __name__ == "__main__":
    kb = Keyboard()
    kb.run_game()
