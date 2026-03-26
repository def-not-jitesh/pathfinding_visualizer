import pygame
from typing import Callable
from state import State
from grid import Grid
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.a_star import astar


# --- Button action functions ---

def run_bfs():
    state = State()
    if not state.starting_selected or not state.ending_selected:
        print("select start and end nodes first")
        return
    state.create_walls = False
    state.select_nodes = False
    state.bfs_run = True
    print("starting bfs search")
    bfs()
    state.bfs_run = False
    state.create_walls = True
    state.select_nodes = True


def run_dfs():
    state = State()
    if not state.starting_selected or not state.ending_selected:
        print("select start and end nodes first")
        return
    state.create_walls = False
    state.select_nodes = False
    state.dfs_run = True
    print("starting dfs search")
    dfs()
    state.dfs_run = False
    state.create_walls = True
    state.select_nodes = True


def run_astar():
    state = State()
    if not state.starting_selected or not state.ending_selected:
        print("select start and end nodes first")
        return
    state.create_walls = False
    state.select_nodes = False
    state.astar_run = True
    print("starting a* search")
    astar()
    state.astar_run = False
    state.create_walls = True
    state.select_nodes = True


def set_size():
    state = State()
    if state.size_ok:
        return
    grid = Grid()
    grid.build()
    print(f"grid built with box size {grid.box_length}")


def clear_grid():
    state = State()
    while state.clear:
        node = state.clear[-1]
        if node != state.starting_node and node != state.ending_node:
            state.grid[node[0]][node[1]][1] = 0
        state.clear.pop()


# --- Button class ---

class Button:
    my_font = None
    color = 'red'

    def __init__(self, text: str, pos: tuple, on_click: Callable, *args, **kwargs):
        self.text = text
        self.pos = pos
        self._on_click = on_click
        self._args = args
        self._kwargs = kwargs

        if Button.my_font is None:
            Button.my_font = pygame.font.Font(None, 50)

        self.text_surface = Button.my_font.render(text, False, Button.color)
        self.text_surface_rect = self.text_surface.get_rect(topleft=pos)
        self.bound = (self.text_surface_rect.width, self.text_surface_rect.height)

    def click(self):
        self._on_click(*self._args, **self._kwargs)


# --- ButtonManager singleton ---

class ButtonManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "_buttons"):
            return
        self._buttons: list[Button] = []

    def add(self, text: str, pos: tuple, fn: Callable, *args, **kwargs):
        self._buttons.append(Button(text, pos, fn, *args, **kwargs))

    def update(self, screen):
        for button in self._buttons:
            screen.blit(button.text_surface, button.pos)
            pygame.draw.rect(screen, Button.color, button.text_surface_rect, 2)

    def on_click(self, mouse_pos: tuple):
        x, y = mouse_pos
        for button in self._buttons:
            dx = x - button.pos[0]
            dy = y - button.pos[1]
            if 0 <= dx <= button.bound[0] and 0 <= dy <= button.bound[1]:
                button.click()
                return
