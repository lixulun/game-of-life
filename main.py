import random
from mimetypes import init

from pyray import *

# generations per second
speed = 15
cell_width = 5
cell_height = 5
row_cells = 200
col_cells = 150
window_width = cell_width * row_cells
window_height = cell_height * col_cells
frames = 0
generations = 0
lives = 0
initial_cells = []
for c in range(col_cells):
    initial_cells.append([])
    for r in range(row_cells):
        initial_cells[c].append(1 if random.random() > 0.75 else 0)


def init():
    global frames, generations, initial_cells
    frames = 0
    generations = 0
    lives = 0
    initial_cells = []
    for c in range(col_cells):
        initial_cells.append([])
        for r in range(row_cells):
            initial_cells[c].append(1 if random.random() > 0.75 else 0)
    count_lives(initial_cells)


def count_lives(cells):
    global lives
    lives = 0
    for row in cells:
        for cell in row:
            if cell:
                lives += 1


def next_generation(cells):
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
                if cells[(c + d[0]) % col_cells][(r + d[1]) % row_cells]:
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
    count_lives(new_cells)
    return new_cells


def draw_cells(cells):
    for c, rows in enumerate(cells):
        for r, cell in enumerate(rows):
            if cell:
                draw_rectangle(
                    r * cell_width,
                    c * cell_height,
                    cell_width,
                    cell_height,
                    DARKGREEN,
                )


def main():
    global frames, generations
    init_window(window_width, window_height, "Game of life")
    set_target_fps(15)
    current_cells = initial_cells
    while not window_should_close():
        if is_key_pressed(KEY_R):
            init()
            current_cells = initial_cells
        begin_drawing()
        real_fps = get_fps()
        frames_per_generation = int(real_fps / speed)
        clear_background(RAYWHITE)
        if frames_per_generation > 0 and frames % frames_per_generation == 0:
            current_cells = next_generation(current_cells)
            generations += 1
        draw_cells(current_cells)
        frames += 1
        draw_text(f"Generation: {generations}", 10, 10, 32, BLACK)
        draw_text(f"Lives: {lives}", 10, 52, 32, BLACK)
        draw_text(f"FPS: {get_fps()}", 10, 94, 32, BLACK)
        end_drawing()
    close_window()


if __name__ == "__main__":
    main()
