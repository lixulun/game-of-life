import random

import pyray as ray


class Game:
    def __init__(
        self,
        speed=15,
        cell_width=5,
        cell_height=5,
        cells_per_row=200,
        cells_per_col=150,
        initial_live_ratio=0.25,
    ):
        self._speed = speed
        self._cell_width = cell_width
        self._cell_height = cell_height
        self._cells_per_row = cells_per_row
        self._cells_per_col = cells_per_col
        self._generations = 0
        self._cells = []
        self._initial_lives_ratio = initial_live_ratio
        self._frames = 0

        self.window_width = cell_width * cells_per_row
        self.window_height = cell_height * cells_per_col
        self.lives = 0

        self._init_cells()

    def _compute_lives(self):
        lives = 0
        for row in self._cells:
            for cell in row:
                if cell:
                    lives += 1
        self.lives = lives

    def _init_cells(self):
        initial_cells = []
        for c in range(self._cells_per_col):
            initial_cells.append([])
            for r in range(self._cells_per_row):
                initial_cells[c].append(
                    1 if random.random() > (1 - self._initial_lives_ratio) else 0
                )
        self._cells = initial_cells
        self._compute_lives()

    def _next_generation(self):
        cells = self._cells
        new_cells = []
        for c, cols in enumerate(cells):
            new_cells.append([])
            for r, cell in enumerate(cells[c]):
                neighbors = 0
                directions = [
                    (-1, -1),
                    (-1, 0),
                    (-1, 1),
                    (0, 1),
                    (1, 1),
                    (1, 0),
                    (1, -1),
                    (0, -1),
                ]
                for d in directions:
                    if cells[(c + d[0]) % self._cells_per_col][
                        (r + d[1]) % self._cells_per_row
                    ]:
                        neighbors += 1
                if cell and neighbors < 2:
                    new_cells[c].append(0)
                elif cell and neighbors in (2, 3):
                    new_cells[c].append(1)
                elif cell and neighbors > 3:
                    new_cells[c].append(0)
                elif not cell and neighbors == 3:
                    new_cells[c].append(1)
                else:
                    new_cells[c].append(0)
        self._cells = new_cells
        self._generations += 1
        self._compute_lives()

    def _draw_cells(self):
        cells = self._cells
        for c, rows in enumerate(cells):
            for r, cell in enumerate(rows):
                if cell:
                    ray.draw_rectangle(
                        r * self._cell_width,
                        c * self._cell_height,
                        self._cell_width,
                        self._cell_height,
                        ray.DARKGREEN,
                    )

    def tick(self):
        real_fps = ray.get_fps()
        frames_per_generation = int(real_fps / self._speed)
        ray.clear_background(ray.RAYWHITE)
        if frames_per_generation > 0 and self._frames % frames_per_generation == 0:
            self._next_generation()
        self._draw_cells()
        ray.draw_text(f"Generation: {self._generations}", 10, 10, 32, ray.BLACK)
        ray.draw_text(f"Lives: {self.lives}", 10, 52, 32, ray.BLACK)
        ray.draw_text(f"FPS: {real_fps}", 10, 94, 32, ray.BLACK)
        self._frames += 1


def main():
    game = Game()
    ray.init_window(game.window_width, game.window_height, "Game of life")
    ray.set_target_fps(15)
    while not ray.window_should_close():
        if ray.is_key_pressed(ray.KEY_R):
            game = Game()
        ray.begin_drawing()
        game.tick()
        ray.end_drawing()
    ray.close_window()


if __name__ == "__main__":
    main()
