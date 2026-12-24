import pygame


class Board:

    # positions: 6 different 64-bit numbers
    # pawns, knights, bishops, rooks, queens, kings
    def __init__(self, positions: tuple, is_black: bool, WINDOW_WIDTH, WINDOW_HEIGHT):
        self.positions = positions
        self.is_black = is_black
        self.WINDOW_WIDTH = WINDOW_WIDTH
        self.WINDOW_HEIGHT = WINDOW_HEIGHT


    def draw_background(self, screen: pygame.Surface):

        dark_square = True

        DARK_SQUARE_COLOR = "#769656"
        LIGHT_SQUARE_COLOR = "#EEEED2"

        # iterate through board
        for x in range(8):
        
            for y in range(8):

                # if the color is green, then make it green
                # otherwise, make it white
                if self.is_black:
                    if dark_square:
                        pygame.draw.rect(screen, DARK_SQUARE_COLOR, (x*100, y*100, self.WINDOW_WIDTH/8, self.WINDOW_HEIGHT/8))
                    else:
                        pygame.draw.rect(screen, LIGHT_SQUARE_COLOR, (x*100, y*100, self.WINDOW_WIDTH/8, self.WINDOW_HEIGHT/8))

                else:
                    if dark_square:
                        pygame.draw.rect(screen, LIGHT_SQUARE_COLOR, (x*100, y*100, self.WINDOW_WIDTH/8, self.WINDOW_HEIGHT/8))
                    else:
                        pygame.draw.rect(screen, DARK_SQUARE_COLOR, (x*100, y*100, self.WINDOW_WIDTH/8, self.WINDOW_HEIGHT/8))

                # flip color at every y
                dark_square = not dark_square

            # flip the color at every x
            dark_square = not dark_square

    def draw_piece(self, screen: pygame.Surface, position:tuple, piece: str):

        img = pygame.image.load(f"assets/{piece}.png").convert_alpha()
        screen.blit(img, position)
                

    def draw_pieces(self, screen: pygame.Surface):
        pass



