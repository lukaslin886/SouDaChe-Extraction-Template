import pygame
import random
import math
from entities import Player, Enemy, Bullet, Loot, load_image

class Game:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        # Create background
        self.background = pygame.Surface((width, height))
        floor_tile = load_image("floor.png")
        for x in range(0, width, floor_tile.get_width()):
            for y in range(0, height, floor_tile.get_height()):
                self.background.blit(floor_tile, (x, y))
                
        self.player = Player(width // 2, height // 2)
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.loot = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()
        
        self.all_sprites.add(self.player)
        
        self.extraction_zone = pygame.Rect(width - 100, height - 100, 80, 80)
        self.game_over = False
        self.escaped = False
        self.message = ""

        # Spawn initial enemies
        for _ in range(5):
            self.spawn_enemy()

        # Spawn initial loot
        for _ in range(5):
            self.spawn_loot()

    def spawn_enemy(self):
        x = random.randint(0, self.width)
        y = random.randint(0, self.height)
        # Don't spawn too close to player
        while self.player.position.distance_to(pygame.math.Vector2(x, y)) < 200:
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            
        enemy = Enemy(x, y)
        self.enemies.add(enemy)
        self.all_sprites.add(enemy)

    def spawn_loot(self):
        x = random.randint(50, self.width - 50)
        y = random.randint(50, self.height - 50)
        item_type = random.choice(["ammo", "bandage", "gold_duck"])
        loot = Loot(x, y, item_type)
        self.loot.add(loot)
        self.all_sprites.add(loot)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        dx = 0
        dy = 0
        if keys[pygame.K_w]: dy = -1
        if keys[pygame.K_s]: dy = 1
        if keys[pygame.K_a]: dx = -1
        if keys[pygame.K_d]: dx = 1
        
        self.player.move(dx, dy)

        # Mouse for shooting
        mouse_buttons = pygame.mouse.get_pressed()
        if mouse_buttons[0]: # Left click
            self.shoot()

    def shoot(self):
        if self.player.ammo > 0:
            # Simple cooldown check could be added here
            mx, my = pygame.mouse.get_pos()
            angle = math.atan2(my - self.player.position.y, mx - self.player.position.x)
            bullet = Bullet(self.player.position.x, self.player.position.y, angle)
            self.bullets.add(bullet)
            self.all_sprites.add(bullet)
            self.player.ammo -= 1

    def update(self):
        if self.game_over or self.escaped:
            return

        self.handle_input()
        
        # Update entities separately to handle different arguments
        self.bullets.update()
        self.enemies.update(self.player)
        self.loot.update()
        self.player.update()

        # Bullet collisions with enemies
        hits = pygame.sprite.groupcollide(self.enemies, self.bullets, False, True)
        for enemy, bullets in hits.items():
            enemy.health -= 10
            if enemy.health <= 0:
                enemy.kill()
                # Chance to drop loot
                if random.random() < 0.5:
                    loot = Loot(enemy.position.x, enemy.position.y, "gold_duck")
                    self.loot.add(loot)
                    self.all_sprites.add(loot)

        # Player collisions with loot
        picked_up = pygame.sprite.spritecollide(self.player, self.loot, True)
        for item in picked_up:
            if item.item_type == "ammo":
                self.player.ammo += 10
                self.message = "Picked up Ammo!"
            elif item.item_type == "bandage":
                self.player.heal(20)
                self.message = "Used Bandage!"
            elif item.item_type == "gold_duck":
                self.player.inventory.append("Gold Duck")
                self.message = "Found a Gold Duck!"

        # Check extraction
        if self.extraction_zone.colliderect(self.player.rect):
            self.escaped = True
            self.message = "ESCAPED FROM DUCKOV!"

        # Check death
        if not self.player.is_alive:
            self.game_over = True
            self.message = "YOU DIED"

    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        
        # Draw extraction zone
        pygame.draw.rect(screen, (0, 255, 255), self.extraction_zone, 2)
        # Add label for extraction
        font = pygame.font.SysFont("Arial", 14)
        ex_text = font.render("EXTRACTION", True, (0, 255, 255))
        screen.blit(ex_text, (self.extraction_zone.x + 5, self.extraction_zone.y + 5))
        
        self.all_sprites.draw(screen)
        
        # UI
        font = pygame.font.SysFont("Arial", 18)
        
        # Health
        hp_text = font.render(f"Health: {self.player.health}", True, (255, 255, 255))
        screen.blit(hp_text, (10, 10))
        
        # Ammo
        ammo_text = font.render(f"Ammo: {self.player.ammo}", True, (255, 255, 255))
        screen.blit(ammo_text, (10, 30))
        
        # Inventory
        inv_text = font.render(f"Loot: {len(self.player.inventory)} items", True, (255, 255, 255))
        screen.blit(inv_text, (10, 50))
        
        # Message
        if self.message:
            msg_text = font.render(self.message, True, (255, 255, 0))
            screen.blit(msg_text, (self.width // 2 - msg_text.get_width() // 2, 50))

        if self.game_over:
            over_text = font.render("GAME OVER - Press R to Restart", True, (255, 0, 0))
            screen.blit(over_text, (self.width // 2 - over_text.get_width() // 2, self.height // 2))
            
        if self.escaped:
            win_text = font.render("EXTRACTION SUCCESSFUL - Press R to Restart", True, (0, 255, 0))
            screen.blit(win_text, (self.width // 2 - win_text.get_width() // 2, self.height // 2))

import math
