"""Define the Leaked File enemy and its stats."""

from pathlib import Path
from typing import ClassVar

from program_files.path_finder import get_project_root as project_root
from program_files.screen.types.gameplay.enemy.enemy import (
    Enemy,
    EnemyImageSprite,
    EnemyLevel,
)


class LeakedFile(Enemy):
    """The spawner enemy archetypes spawnling - high speed, low health
    with no special powers."""

    # Spawnlings give no money so a surviving Trojan cannot fund towers.
    LEVELS: ClassVar[tuple[EnemyLevel, ...]] = (
        EnemyLevel(10, 30, 0),
        EnemyLevel(13, 33, 0),
        EnemyLevel(18, 36, 0),
        EnemyLevel(25, 39, 0),
        EnemyLevel(34, 42, 0),
        EnemyLevel(45, 46, 0),
        EnemyLevel(58, 50, 0),
        EnemyLevel(75, 53, 0),
    )
    LEAKED_FILE_IMG: ClassVar[Path] = (
        project_root() / "asset_files" / "leakedfile" / "leaked_file.png"
    )
    SUPPORTS_DIRECTIONS = False

    def __init__(
        self,
        path: tuple[tuple[float, float], ...],
        level: int = 1,
    ) -> None:
        """Set the spawnling's level and load its image."""
        super().__init__(path, level)
        self.direction_sprites = {
            "default": EnemyImageSprite(self.LEAKED_FILE_IMG)
        }
        self.update_direction_sprite()
