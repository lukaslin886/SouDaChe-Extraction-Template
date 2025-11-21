import pygame
import os
import math

# Initialize pygame
pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN_ARMY = (56, 76, 44)
RED_ANGRY = (180, 30, 30)
YELLOW_GOLD = (255, 215, 0)
YELLOW_SHINE = (255, 250, 200)
ORANGE_BEAK = (255, 140, 0)
GRAY_METAL = (100, 100, 100)
GRAY_LIGHT = (150, 150, 150)
GRAY_DARK = (50, 50, 50)
BROWN_VEST = (101, 67, 33)

ASSETS_DIR = "EscapeFromDuckov/assets"
if not os.path.exists(ASSETS_DIR):
    os.makedirs(ASSETS_DIR)

def save_surface(surface, filename):
    pygame.image.save(surface, os.path.join(ASSETS_DIR, filename))
    print(f"Saved {filename}")

def draw_realistic_duck(color, is_player=True):
    size = 64 # Increased resolution
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    
    cx, cy = size // 2, size // 2
    
    # Body (Oval)
    body_rect = pygame.Rect(cx - 15, cy - 10, 30, 25)
    pygame.draw.ellipse(surf, color, body_rect)
    
    # Wing (Darker shade)
    wing_color = (max(0, color[0]-30), max(0, color[1]-30), max(0, color[2]-30))
    wing_rect = pygame.Rect(cx - 12, cy - 5, 24, 15)
    pygame.draw.ellipse(surf, wing_color, wing_rect)
    
    # Head (Circle)
    head_pos = (cx + 10, cy - 10)
    pygame.draw.circle(surf, color, head_pos, 12)
    
    # Eye (White background, black pupil)
    pygame.draw.circle(surf, WHITE, (head_pos[0] + 4, head_pos[1] - 4), 4)
    pygame.draw.circle(surf, BLACK, (head_pos[0] + 5, head_pos[1] - 4), 2)
    # Angry eyebrow for enemy
    if not is_player:
        pygame.draw.line(surf, BLACK, (head_pos[0] + 2, head_pos[1] - 8), (head_pos[0] + 8, head_pos[1] - 5), 2)

    # Beak
    beak_points = [
        (head_pos[0] + 10, head_pos[1] - 2),
        (head_pos[0] + 18, head_pos[1] + 2),
        (head_pos[0] + 10, head_pos[1] + 6)
    ]
    pygame.draw.polygon(surf, ORANGE_BEAK, beak_points)
    
    # Tactical Gear
    if is_player:
        # Helmet
        pygame.draw.arc(surf, GREEN_ARMY, (head_pos[0] - 13, head_pos[1] - 14, 26, 20), 0, 3.14, 12)
        # Vest
        pygame.draw.rect(surf, BROWN_VEST, (cx - 10, cy - 8, 20, 20), border_radius=5)
    else:
        # Bandana or different helmet for enemy
        pygame.draw.rect(surf, (50, 50, 50), (head_pos[0] - 12, head_pos[1] - 12, 24, 8)) # Headband

    # Gun (AK-47 style silhouette)
    gun_color = (20, 20, 20)
    gun_start = (cx + 5, cy + 5)
    # Stock
    pygame.draw.line(surf, (101, 67, 33), (gun_start[0]-5, gun_start[1]+5), gun_start, 4)
    # Body
    pygame.draw.rect(surf, gun_color, (gun_start[0], gun_start[1]-2, 20, 6))
    # Barrel
    pygame.draw.rect(surf, (40, 40, 40), (gun_start[0]+20, gun_start[1], 10, 2))
    # Magazine
    pygame.draw.arc(surf, (30, 30, 30), (gun_start[0]+5, gun_start[1], 10, 15), 3.14, 4.71, 3)

    return surf

def create_assets():
    # 1. Player (Tactical Duck)
    player_surf = draw_realistic_duck((255, 255, 0), is_player=True)
    save_surface(player_surf, "player.png")

    # 2. Enemy (Angry Duck)
    enemy_surf = draw_realistic_duck((200, 50, 50), is_player=False)
    save_surface(enemy_surf, "enemy.png")

    # 3. Loot: Ammo Box (Military Style)
    ammo_surf = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.rect(ammo_surf, (60, 80, 60), (5, 10, 30, 20), border_radius=2) # Box
    pygame.draw.rect(ammo_surf, (40, 60, 40), (5, 10, 30, 20), 2) # Border
    pygame.draw.line(ammo_surf, (40, 60, 40), (5, 15), (35, 15), 1) # Lid line
    # Bullets icon
    pygame.draw.rect(ammo_surf, YELLOW_GOLD, (12, 18, 4, 8))
    pygame.draw.rect(ammo_surf, YELLOW_GOLD, (18, 18, 4, 8))
    pygame.draw.rect(ammo_surf, YELLOW_GOLD, (24, 18, 4, 8))
    save_surface(ammo_surf, "loot_ammo.png")

    # 4. Loot: Medkit (Realistic)
    medkit_surf = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.rect(medkit_surf, (220, 220, 220), (5, 5, 30, 25), border_radius=3) # Bag
    pygame.draw.rect(medkit_surf, (200, 0, 0), (17, 10, 6, 15)) # Cross V
    pygame.draw.rect(medkit_surf, (200, 0, 0), (12, 15, 16, 5)) # Cross H
    # Handle
    pygame.draw.arc(medkit_surf, (50, 50, 50), (15, 0, 10, 10), 0, 3.14, 2)
    save_surface(medkit_surf, "loot_bandage.png")

    # 5. Loot: Gold Duck (Trophy Style)
    gold_surf = pygame.Surface((40, 40), pygame.SRCALPHA)
    # Base
    pygame.draw.rect(gold_surf, (139, 69, 19), (10, 30, 20, 5))
    # Duck Body
    pygame.draw.ellipse(gold_surf, YELLOW_GOLD, (10, 15, 20, 15))
    # Duck Head
    pygame.draw.circle(gold_surf, YELLOW_GOLD, (25, 12), 8)
    # Beak
    pygame.draw.polygon(gold_surf, YELLOW_GOLD, [(30, 10), (38, 12), (30, 14)])
    # Shine effects
    pygame.draw.line(gold_surf, WHITE, (15, 15), (18, 12), 2)
    pygame.draw.circle(gold_surf, WHITE, (25, 10), 2)
    save_surface(gold_surf, "loot_gold_duck.png")

    # 6. Bullet (High Caliber)
    bullet_surf = pygame.Surface((12, 6), pygame.SRCALPHA)
    pygame.draw.ellipse(bullet_surf, (200, 150, 50), (0, 0, 12, 6)) # Brass
    pygame.draw.ellipse(bullet_surf, (150, 150, 150), (8, 0, 4, 6)) # Tip
    save_surface(bullet_surf, "bullet.png")

    # 7. Floor (Concrete with cracks)
    floor_surf = pygame.Surface((128, 128))
    floor_surf.fill((60, 60, 65)) # Base concrete
    # Noise
    for _ in range(50):
        x = int(os.urandom(1)[0]) % 128
        y = int(os.urandom(1)[0]) % 128
        c = int(os.urandom(1)[0]) % 20 + 50
        pygame.draw.circle(floor_surf, (c, c, c), (x, y), 1)
    # Cracks
    pygame.draw.line(floor_surf, (40, 40, 40), (20, 20), (40, 35), 1)
    pygame.draw.line(floor_surf, (40, 40, 40), (40, 35), (35, 50), 1)
    save_surface(floor_surf, "floor.png")

if __name__ == "__main__":
    create_assets()
    pygame.quit()
