import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
from pathlib import Path
import pygame
from lily_bouquet import Painter, WIDTH, HEIGHT
def main():
    pygame.init()
    try:
        pygame.display.set_mode((1, 1))
        print("Rendering Lily Bouquet PNG...")
        image = Painter(WIDTH, HEIGHT).draw()
        target = Path(__file__).parent / "public" / "lily.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        pygame.image.save(image, str(target))
        print(f"Saved: {target}")
    finally:
        pygame.quit()
if __name__ == "__main__":
    main()
