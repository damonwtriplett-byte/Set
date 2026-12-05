import pygame as py
import MainMenu 
import GameBoard
#import ScoreBoard
import Settings

class MenuManager:
    def __init__(self):
        py.init()

        WINDOW_WIDTH = 1000
        WINDOW_HEIGHT = 750

        self.window = py.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

        self.screens = {
            'main' : MainMenu.MainMenu(self),
            'game' : GameBoard.GameBoard(self),
            #'score' : ScoreBoard.ScoreBoard(self),
            'settings' : Settings.Settings(self),
        }

        self.current_screen = self.screens['main']

    def change_screens(self, screen):
        self.current_screen.exit()
        self.current_screen = self.screens[screen]

    def run(self):
        running = True

        while running:
            for event in py.event.get():
                if event.type == py.QUIT:
                    running = False
                
                self.current_screen.do_event(event)

            self.current_screen.draw()

            py.display.flip()


        py.quit()

        
