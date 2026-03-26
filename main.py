import pygame
from state import State
from grid import Grid
from slider import Slider
from buttons import ButtonManager, run_bfs, run_dfs, run_astar, set_size, clear_grid

pygame.init()

SCREEN_WIDTH = 1600
SCREEN_HEIGHT = 900

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pathfinding Visualizer")

# --- Singletons ---
state = State()
grid = Grid()
slider = Slider()
button_manager = ButtonManager()

# --- Register buttons ---
button_manager.add('BFS',     (1050, 625), run_bfs)
button_manager.add('DFS',     (1050, 750), run_dfs)
button_manager.add('A*',      (1350, 625), run_astar)
button_manager.add('SIZE OK', (350,  800), set_size)
button_manager.add('CLEAR',   (350,  600), clear_grid)

clock = pygame.time.Clock()
running = True

while running:
    screen.fill('black')
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Place start node — press A
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a and state.size_ok and not state.starting_selected:
                row = int(mouse_pos[1] / grid.box_length)
                col = int(mouse_pos[0] / grid.box_length)
                if 0 <= row < len(state.grid) and 0 <= col < len(state.grid[0]):
                    state.grid[row][col][1] = 5
                    state.starting_node = (row, col)
                    state.starting_selected = True

        # Place end node — press L
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_l and state.size_ok and not state.ending_selected:
                row = int(mouse_pos[1] / grid.box_length)
                col = int(mouse_pos[0] / grid.box_length)
                if 0 <= row < len(state.grid) and 0 <= col < len(state.grid[0]):
                    state.grid[row][col][1] = 10
                    state.ending_node = (row, col)
                    state.ending_selected = True

        # Draw walls on mouse hold
        if event.type == pygame.MOUSEBUTTONDOWN or (
            event.type == pygame.MOUSEMOTION and pygame.mouse.get_pressed()[0]
        ):
            if state.size_ok and state.create_walls and mouse_pos[1] < grid.height:
                grid.on_click(mouse_pos)

        # Button clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            button_manager.on_click(mouse_pos)

    # --- Draw ---
    grid.update(screen)
    slider.update(screen)
    button_manager.update(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
