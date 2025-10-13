import sys
from dataclasses import dataclass
from typing import Dict, Optional, Tuple

import pygame

# --- Configuration ---------------------------------------------------------
CELL_SIZE = 10
GRID_WIDTH = 80
GRID_HEIGHT = 60
WINDOW_SIZE = (GRID_WIDTH * CELL_SIZE, GRID_HEIGHT * CELL_SIZE)
FPS = 30

COLOR_BG = (10, 10, 10)
COLOR_GRID = (25, 25, 25)
COLOR_P1 = (0, 200, 255)
COLOR_P2 = (255, 120, 0)
COLOR_TEXT = (220, 220, 220)

LEFT_ROTATION = {
    (1, 0): (0, -1),
    (0, -1): (-1, 0),
    (-1, 0): (0, 1),
    (0, 1): (1, 0),
}
RIGHT_ROTATION = {value: key for key, value in LEFT_ROTATION.items()}


@dataclass
class Player:
    name: str
    color: Tuple[int, int, int]
    position: Tuple[int, int]
    direction: Tuple[int, int]
    left_key: int
    right_key: int
    alive: bool = True

    def turn_left(self) -> None:
        self.direction = LEFT_ROTATION[self.direction]

    def turn_right(self) -> None:
        self.direction = RIGHT_ROTATION[self.direction]

    def advance(self) -> Tuple[int, int]:
        x, y = self.position
        dx, dy = self.direction
        self.position = (x + dx, y + dy)
        return self.position


class TronGame:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Tron Light Cycles")
        self.screen = pygame.display.set_mode(WINDOW_SIZE)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 32)

        self.players = self._create_players()
        self.occupied: Dict[Tuple[int, int], str] = {}
        self._occupy_start_positions()
        self.running = True
        self.round_over = False
        self.winner: Optional[Player] = None

    def _create_players(self) -> Tuple[Player, Player]:
        p1 = Player(
            name="Player 1",
            color=COLOR_P1,
            position=(GRID_WIDTH // 4, GRID_HEIGHT // 2),
            direction=(1, 0),
            left_key=pygame.K_a,
            right_key=pygame.K_d,
        )
        p2 = Player(
            name="Player 2",
            color=COLOR_P2,
            position=(GRID_WIDTH * 3 // 4, GRID_HEIGHT // 2),
            direction=(-1, 0),
            left_key=pygame.K_LEFT,
            right_key=pygame.K_RIGHT,
        )
        return p1, p2

    def _occupy_start_positions(self) -> None:
        self.occupied.clear()
        for player in self.players:
            self.occupied[player.position] = player.name

    def reset_round(self) -> None:
        self.players = self._create_players()
        self._occupy_start_positions()
        self.round_over = False
        self.winner = None

    def handle_input(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    return
                if event.key == pygame.K_r and self.round_over:
                    self.reset_round()
                    continue
                for player in self.players:
                    if not player.alive:
                        continue
                    if event.key == player.left_key:
                        player.turn_left()
                    elif event.key == player.right_key:
                        player.turn_right()

    def update(self) -> None:
        if self.round_over:
            return

        for player in self.players:
            if not player.alive:
                continue
            new_position = player.advance()
            if self._is_collision(new_position):
                player.alive = False
                self.round_over = True
            else:
                self.occupied[new_position] = player.name

        alive_players = [p for p in self.players if p.alive]
        if len(alive_players) == 1:
            self.winner = alive_players[0]
            self.round_over = True
        elif len(alive_players) == 0:
            self.round_over = True

    def _is_collision(self, position: Tuple[int, int]) -> bool:
        x, y = position
        out_of_bounds = x < 0 or y < 0 or x >= GRID_WIDTH or y >= GRID_HEIGHT
        return out_of_bounds or position in self.occupied

    def draw(self) -> None:
        self.screen.fill(COLOR_BG)
        self._draw_grid()
        for position, owner in self.occupied.items():
            player_color = COLOR_P1 if owner == "Player 1" else COLOR_P2
            self._draw_cell(position, player_color)

        for player in self.players:
            if player.alive:
                self._draw_cell(player.position, player.color)

        if self.round_over:
            self._draw_result()

        pygame.display.flip()

    def _draw_grid(self) -> None:
        for x in range(0, WINDOW_SIZE[0], CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (x, 0), (x, WINDOW_SIZE[1]))
        for y in range(0, WINDOW_SIZE[1], CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (0, y), (WINDOW_SIZE[0], y))

    def _draw_cell(self, position: Tuple[int, int], color: Tuple[int, int, int]) -> None:
        rect = pygame.Rect(position[0] * CELL_SIZE, position[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, color, rect)

    def _draw_result(self) -> None:
        if self.winner is None:
            message = "Draw!"
        else:
            message = f"{self.winner.name} wins!"
        text = self.font.render(message + "  Press R to restart", True, COLOR_TEXT)
        rect = text.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2))
        self.screen.blit(text, rect)

    def run(self) -> None:
        while self.running:
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


def main() -> None:
    game = TronGame()
    game.run()


if __name__ == "__main__":
    main()
