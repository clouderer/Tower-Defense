"""Define the BitBlaster tower."""

from pathlib import Path
from typing import ClassVar

import pygame

from program_files.path_finder import get_project_root as project_root
from program_files.screen.types.gameplay.tower.tower import Tower, TowerLevel


class BitBlaster(Tower):
    """Tower with quick attacks at a short range."""
    NAME: ClassVar[str] = "BIT_BLASTER"
    COST: ClassVar[int] = 120
    UPGRADE_LEVELS: ClassVar[tuple[TowerLevel, ...]] = (
        TowerLevel(60, 2, 180, 100),
        TowerLevel(70, 3, 150, 400),
        TowerLevel(80, 5, 120, None),
    )

    BITBLASTER_ASSET_DIR: ClassVar[Path] = (
        project_root() / "asset_files" / "bitblaster"
    )
    PROJECTILE_SHEET: ClassVar[Path] = (
        BITBLASTER_ASSET_DIR / "bitblaster_projectile_sheet.png"
    )
    IMPACT_SHEET: ClassVar[Path] = (
        BITBLASTER_ASSET_DIR / "bitblaster_impact_sheet.png"
    )
    RANGE_SHEETS: ClassVar[tuple[Path, ...]] = (
        BITBLASTER_ASSET_DIR / "bitblaster_level_1_60px_sheet.png",
        BITBLASTER_ASSET_DIR / "bitblaster_level_2_70px_sheet.png",
        BITBLASTER_ASSET_DIR / "bitblaster_level_3_80px_sheet.png",
    )

    def __init__(self, tower_slot: "TowerSlot") -> None:
        """Load the BitBlaster's images and place it on its slot."""
        super().__init__(tower_slot)

        self.image = pygame.image.load(
            self.BITBLASTER_ASSET_DIR / "bitblaster.png")

        self.rect = self.get_rect()

        self.overlay_img = pygame.image.load(
            self.BITBLASTER_ASSET_DIR / "bitblaster_overlay.png")

        self.sidebar = pygame.image.load(
            self.BITBLASTER_ASSET_DIR / "bitblaster_sidebar.png")
