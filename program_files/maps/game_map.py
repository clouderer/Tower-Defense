"""Keep the map image, route, and tower positions together."""

from pathlib import Path

import pygame

from program_files.path_finder import get_project_root as project_root


MAP_ASSET_DIR = project_root() / "asset_files" / "maps"


class GameMap:
    """Store the image, enemy path, and tower slots for one map."""

    def __init__(
        self,
        image: pygame.Surface | Path,
        enemy_path: tuple[tuple[int, int], ...],
        tower_positions: tuple[tuple[int, int], ...],
    ) -> None:
        """
        Store the map image, enemy path, and available tower slots.
        """
        self.image = image
        self.width, self.height = image.get_size()

        self.enemy_path = enemy_path
        self.spawn_position = enemy_path[0]
        self.exit_position = enemy_path[-1]

        self.tower_positions = tower_positions


# Hardcoded enemy path points for the Neon Grid map.
NEON_GRID_PATH = (
    (1, 176),
    (26, 176),
    (26, 76),
    (126, 76),
    (126, 176),
    (76, 176),
    (76, 276),
    (226, 276),
    (226, 176),
    (176, 176),
    (176, 76),
    (326, 76),
    (326, 176),
    (276, 176),
    (276, 276),
    (426, 276),
    (426, 176),
    (376, 176),
    (376, 76),
    (526, 76),
    (526, 201),
)

# Hardcoded tower positions for the Neon Grid map.
NEON_GRID_TOWER_POSITIONS = (
    (51, 101),
    (76, 101),
    (51, 126),
    (76, 126),
    (101, 201),
    (126, 201),
    (151, 201),
    (176, 201),
    (101, 226),
    (126, 226),
    (151, 226),
    (176, 226),
    (201, 101),
    (226, 101),
    (251, 101),
    (276, 101),
    (201, 126),
    (226, 126),
    (251, 126),
    (276, 126),
    (301, 201),
    (326, 201),
    (351, 201),
    (376, 201),
    (301, 226),
    (326, 226),
    (351, 226),
    (376, 226),
    (401, 101),
    (426, 101),
    (451, 101),
    (476, 101),
    (401, 126),
    (426, 126),
    (451, 126),
    (476, 126),
)

NEON_GRID_MAP = GameMap(
    pygame.image.load(MAP_ASSET_DIR / "neon_grid.png"),
    NEON_GRID_PATH,
    NEON_GRID_TOWER_POSITIONS,
)
