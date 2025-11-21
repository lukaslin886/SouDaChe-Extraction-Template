import pygame
import math
import random
import os

def load_image(name):
    path = os.path.join("EscapeFromDuckov", "assets", name)
    try:
        image = pygame.image.load(path).convert_alpha()
        return image
    except Exception as e:
        print(f"Error loading {name}: {e}")
        surf = pygame.Surface((20, 20))
        surf.fill((255, 0, 255)) # Magenta error placeholder
        return surf

class Entity(pygame.sprite.Sprite):
    def __init__(self, x, y, image_name=None):
        super().__init__()
        if image_name:
            self.original_image = load_image(image_name)
            self.image = self.original_image.copy()
        else:
            self.image = pygame.Surface((20, 20))
            self.image.fill((255, 0, 255))
            self.original_image = self.image.copy()
            
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.position = pygame.math.Vector2(x, y)
        self.speed = 0

    def update(self):
        pass

class Player(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, "player.png")
        self.speed = 3
        self.health = 100
        self.max_health = 100
        self.inventory = []
        self.ammo = 30
        self.is_alive = True

    def update(self):
        # Rotate to face mouse
        mx, my = pygame.mouse.get_pos()
        dx = mx - self.rect.centerx
        dy = my - self.rect.centery
        angle = math.degrees(math.atan2(-dy, dx)) - 0 # Adjust offset if needed
        self.image = pygame.transform.rotate(self.original_image, angle)
        self.rect = self.image.get_rect(center=self.rect.center)

    def move(self, dx, dy):
        if dx != 0 and dy != 0:
            # Normalize diagonal movement
            dx *= 0.7071
            dy *= 0.7071
        
        self.position.x += dx * self.speed
        self.position.y += dy * self.speed
        self.rect.center = self.position

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.health = 0
            self.is_alive = False

    def heal(self, amount):
        self.health += amount
        if self.health > self.max_health:
            self.health = self.max_health

class Enemy(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, "enemy.png")
        self.speed = 1.5
        self.health = 30
        self.detection_radius = 200
        self.attack_range = 30
        self.damage = 10
        self.attack_cooldown = 0
        self.state = "wander" # wander, chase
        self.wander_target = pygame.math.Vector2(x, y)

    def update(self, player):
        if self.health <= 0:
            self.kill()
            return

        dist_to_player = self.position.distance_to(player.position)

        if dist_to_player < self.detection_radius:
            self.state = "chase"
        else:
            self.state = "wander"

        direction = pygame.math.Vector2(0, 0)

        if self.state == "chase":
            direction = player.position - self.position
            if direction.length() > 0:
                direction = direction.normalize()
            self.position += direction * self.speed
            
            # Attack
            if dist_to_player < self.attack_range:
                if self.attack_cooldown <= 0:
                    player.take_damage(self.damage)
                    self.attack_cooldown = 60 # 1 second at 60 FPS
        
        elif self.state == "wander":
            if self.position.distance_to(self.wander_target) < 5:
                # Pick new random target
                self.wander_target = self.position + pygame.math.Vector2(random.randint(-50, 50), random.randint(-50, 50))
            
            direction = self.wander_target - self.position
            if direction.length() > 0:
                direction = direction.normalize()
            self.position += direction * self.speed

        # Rotate to face movement direction
        if direction.length() > 0:
            angle = math.degrees(math.atan2(-direction.y, direction.x))
            self.image = pygame.transform.rotate(self.original_image, angle)
            self.rect = self.image.get_rect(center=self.rect.center)

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1

        self.rect.center = self.position

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, angle):
        super().__init__()
        self.original_image = load_image("bullet.png")
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.position = pygame.math.Vector2(x, y)
        self.speed = 10
        self.angle = angle
        self.velocity = pygame.math.Vector2(math.cos(self.angle), math.sin(self.angle)) * self.speed
        self.lifetime = 100

    def update(self):
        self.position += self.velocity
        self.rect.center = self.position
        self.lifetime -= 1
        if self.lifetime <= 0:
            self.kill()

class Loot(Entity):
    def __init__(self, x, y, item_type):
        image_name = "loot_ammo.png"
        if item_type == "gold_duck":
            image_name = "loot_gold_duck.png"
        elif item_type == "bandage":
            image_name = "loot_bandage.png"
        elif item_type == "ammo":
            image_name = "loot_ammo.png"
            
        super().__init__(x, y, image_name)
        self.item_type = item_type
