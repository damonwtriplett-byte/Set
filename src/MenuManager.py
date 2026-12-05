import pygame as py
import MainMenu 
import GameBoard
import ScoreBoard

class MenuManager:
    def MenuManager(self):
        py.init()
        WINDOW_WIDTH = 1000
        WINDOW_HEIGHT = 750
        self.window = py.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.screens = {
            'main' = MainMenu()
            'game' = GameBoard()
            'score' = ScoreBoard()
        }
        self.current_screen = 'main'

    def change_screens(self, screen):
        self.current_screen.exit()
        self.current_screen = screen

    def run(self):
        running = True

        while running:
            for event in py.get_event():
                if event.type == py.QUIT:
                    running = False
                
                self.current_screen.doEvent(event)

            self.current_screen.draw()

            py.display.flip()


        py.quit()

        
