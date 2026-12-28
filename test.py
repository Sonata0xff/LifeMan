import pygame
from abc import abstractmethod, ABCMeta
from core import RenderPart
import random

class ExampleRenderPart(RenderPart):
    def __init__(self):
        super().__init__()
        self.x = 0
        self.y = 0

    def render_start(self):
        print("Render start")
        self.x = 305
        self.y = 185

    def render_loop(self) -> bool:
        self.x += random.randint(-5, 5)
        self.y += random.randint(-5, 5)
        return True

    def render_end(self):
        print("Render end")

    def render(self, screen: pygame.Surface):
        pygame.draw.rect(screen, (0, 200, 120), (self.x, self.y, 30, 30))