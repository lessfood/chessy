# Example file showing a basic pygame "game loop"
import pygame, board

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800

# pygame setup
pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()
running = True

chess_board = board.Board((0, 0, 0, 0, 0, 0), False, WINDOW_WIDTH, WINDOW_HEIGHT)




            




while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    # RENDER YOUR GAME HERE
    chess_board.draw_background(screen)
    chess_board.draw_piece(screen, (0, 0), "wb")

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()