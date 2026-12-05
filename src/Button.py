import pygame

class Button:
    def __init__(self, dim, pos, text, text_size, color, window):
        self.dim = dim
        self.pos = pos
        self.rect = pygame.Rect(pos, dim)

        self.font = pygame.font.SysFont('yugothicuiregular', text_size)
        self.text = text
        self.text_box = self.font.render(self.text, True, (255,255,255)) 
        self.center = self.text_box.get_rect(center = self.rect.center)

        self.color = color
        self.window = window

    def clicked(self, event):
        mpos = pygame.mouse.get_pos()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if mpos[0] >= self.pos[0] and mpos[0] <= self.pos[0] + self.dim[0]:
                if mpos[1] >= self.pos[1] and mpos[1] <= self.pos[1] + self.dim[1]:
                    return True

        return False

    def draw(self): 
        pygame.draw.rect(
            self.window, self.color, self.rect, 1 
        )

        self.window.blit(self.text_box, self.center)


