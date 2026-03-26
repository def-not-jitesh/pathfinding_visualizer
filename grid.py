import pygame
from state import State


class Grid:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "height"):
            return

        self.height = 500
        self.width = 1600
        self.box_length = 50

    def build(self):
        """Populate state.grid with rects once size_ok is confirmed."""
        state = State()
        lines_x = int(self.height / self.box_length)
        lines_y = int(self.width / self.box_length)

        state.grid = []
        for i in range(lines_x):
            row = []
            top = i * self.box_length
            for j in range(lines_y):
                left = j * self.box_length
                row.append([pygame.Rect(left, top, self.box_length, self.box_length), 0])
            state.grid.append(row)

        state.size_ok = True

    def update(self, screen):
        state = State()

        if not state.size_ok:
            # Draw empty grid lines
            lines_x = int(self.height / self.box_length)
            lines_y = int(self.width / self.box_length)

            for i in range(lines_x):
                pygame.draw.line(screen, 'red', (0, (i + 1) * self.box_length), (self.width, (i + 1) * self.box_length))
            for i in range(lines_y):
                pygame.draw.line(screen, 'red', ((i + 1) * self.box_length, 0), ((i + 1) * self.box_length, self.height))
        else:
            # Draw filled grid
            colors = {
                0: None,        # empty — outline only
                1: 'white',     # wall
                3: 'pink',
                5: 'blue',      # start
                7: 'purple',    # path
                10: 'green',    # end
            }
            for row in state.grid:
                for cell in row:
                    color = colors.get(cell[1])
                    if color:
                        pygame.draw.rect(screen, color, cell[0])
                    pygame.draw.rect(screen, 'red', cell[0], 1)

    def on_click(self, mouse_pos):
        """Mark a cell as a wall on mouse click."""
        state = State()
        row = int(mouse_pos[1] / self.box_length)
        col = int(mouse_pos[0] / self.box_length)

        if 0 <= row < len(state.grid) and 0 <= col < len(state.grid[0]):
            state.grid[row][col][1] = 1
