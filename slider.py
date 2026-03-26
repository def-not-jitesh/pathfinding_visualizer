import math
import pygame
from state import State
from grid import Grid


class Slider:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "circle_center"):
            return

        self.circle_radius = 10
        self.circle_center = [700, 700]
        self.slider_min = 200
        self.slider_max = 700
        self.slider_y = 700

    def update(self, screen):
        state = State()
        grid = Grid()
        mouse_pos = pygame.mouse.get_pos()

        # Draw base line
        pygame.draw.line(screen, 'red', (self.slider_min, self.slider_y), (self.slider_max, self.slider_y))

        dx = mouse_pos[0] - self.circle_center[0]
        dy = mouse_pos[1] - self.circle_center[1]
        distance = math.sqrt(dx * dx + dy * dy)

        if pygame.mouse.get_pressed()[0] and distance <= self.circle_radius * 5 and not state.size_ok:
            self.circle_center[0] = max(self.slider_min, min(mouse_pos[0], self.slider_max))

            # Map slider position to box_length (10–100)
            ratio = (self.circle_center[0] - self.slider_min) / (self.slider_max - self.slider_min)
            grid.box_length = int(10 + ratio * 90)

        # Draw filled portion and handle
        pygame.draw.line(screen, 'white', (self.slider_min, self.slider_y), (self.circle_center[0] - 10, self.slider_y), 10)
        pygame.draw.circle(screen, 'white', (self.circle_center[0], self.circle_center[1]), self.circle_radius)
