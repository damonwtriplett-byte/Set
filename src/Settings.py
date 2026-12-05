import pygame
import Button

class Settings:
    def __init__(self, manager):
        self.manager = manager
        self.window = manager.window

        self.back_button = Button.Button(
            dim=(100, 50), 
            pos=(self.window.get_rect().center[0] - 50, 400), 
            text='Back', 
            text_size=20, 
            color=(0,0,0), 
            window=self.window
        )
        self.language_button = Button.Button(
            dim=(100, 50), 
            pos=(self.window.get_rect().center[0] - 50, 480), 
            text='Language', 
            text_size=15, 
            color=(0,0,0), 
            window=self.window
        )

        self.font = pygame.font.SysFont('yugothicuiregular', 100)
        self.title = self.font.render(
            "Settings", True, (255,255,255)
        )
        self.center = self.title.get_rect(center=(500, 250))


    def draw(self):
        self.window.fill((50, 50, 50))
        self.window.blit(self.title, self.center)
        self.back_button.draw()
        self.language_button.draw()

    def exit(self):
        pass

    def do_event(self, event):
        if self.back_button.clicked(event):
            self.manager.change_screens('main')
        elif self.language_button.clicked(event):
            pass
            #self.manager.change_screens('settings')


