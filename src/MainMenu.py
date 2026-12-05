import pygame
import Button

class MainMenu:
    def __init__(self, manager):
        self.manager = manager
        self.window = manager.window

        self.play_button = Button.Button(
            dim=(100, 50), 
            pos=(self.window.get_rect().center[0] - 50, 400), 
            text='Play', 
            text_size=20, 
            color=(0,0,0), 
            window=self.window
        )
        self.settings_button = Button.Button(
            dim=(100, 50), 
            pos=(self.window.get_rect().center[0] - 50, 480), 
            text='Settings', 
            text_size=15, 
            color=(0,0,0), 
            window=self.window
        )

        self.font = pygame.font.SysFont('yugothicuiregular', 100)
        self.title = self.font.render(
            "Set", True, (255,255,255)
        )
        self.center = self.title.get_rect(center=(500, 250))


    def draw(self):
        self.window.fill((50, 50, 50))
        self.window.blit(self.title, self.center)
        self.play_button.draw()
        self.settings_button.draw()

    def exit(self):
        pass

    def do_event(self, event):
        if self.play_button.clicked(event):
            self.manager.change_screens('game')
        elif self.settings_button.clicked(event):
            self.manager.change_screens('settings')

