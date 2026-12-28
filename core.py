import pygame
from abc import abstractmethod, ABCMeta

#background color
bg_color = (20, 20, 30)

class RenderPart(metaclass=ABCMeta):
    @abstractmethod
    def render_start(self):
        ...
    @abstractmethod
    def render_loop(self) -> bool:
        ...
    @abstractmethod
    def render_end(self):
        ...
    @abstractmethod
    def render(self, screen: pygame.Surface):
        ...


class RenderManager:
    def __init__(self, window_name, window_size: tuple[int, int], render_parts: list[RenderPart], fps: int = 60):
        pygame.init()
        pygame.display.set_caption(window_name)
        self.__screen = pygame.display.set_mode((window_size[0], window_size[1]))
        self.__render_tick = 0
        self.__render_parts = list(render_parts)
        self.__fps = fps
    
    def render(self):
        try:
            #tmp attr
            if_loop = True
            #loop start
            for i in range(len(self.__render_parts)):
                self.__render_parts[i].render_start()
            self.__render_tick = pygame.time.Clock()
            #loop
            while if_loop:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        if_loop = False
                
                self.__screen.fill(bg_color)
                for i in range(len(self.__render_parts)):
                    if self.__render_parts[i].render_loop() == False:
                        if_loop = False
                        break
                    else:
                        self.__render_parts[i].render(self.__screen)
                pygame.display.flip()
                self.__render_tick.tick(self.__fps)
            #loop end
            for i in range(len(self.__render_parts)):
                self.__render_parts[i].render_end()
            pygame.quit()
        except Exception as e:
            pygame.quit()




