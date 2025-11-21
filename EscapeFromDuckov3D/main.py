from ursina import *
import random

app = Ursina()

# Step 4 (Final): Full Gameplay with Safe Animations
# Restoring Enemies and Loot, but removing complex animations that might cause crashes.

window.title = 'SouDaChe-Extraction-Template'
window.borderless = False
window.fullscreen = False
window.exit_button.visible = False

# Ground
ground = Entity(model='plane', scale=(100, 1, 100), color=color.gray, collider='box')

# Walls
walls = []
for i in range(20):
    x = random.randint(-40, 40)
    z = random.randint(-40, 40)
    s_x = random.randint(2, 10)
    s_z = random.randint(2, 10)
    wall = Entity(model='cube', position=(x, 2, z), scale=(s_x, 4, s_z), color=color.dark_gray, collider='box')
    walls.append(wall)

# Extraction Zone
extraction_zone = Entity(model='cube', position=(45, 0.1, 45), scale=(10, 0.2, 10), color=color.rgba(0, 255, 255, 128), collider='box')

# Player
player = Entity(model='cube', color=color.green, position=(0, 1, 0), collider='box')
player.health = 100
player.ammo = 30
player.inventory = []
player.speed = 10

# Camera
camera.parent = player
camera.position = (0, 0.5, 0)
mouse.locked = True

# Gun
gun = Entity(parent=camera, model='cube', scale=(0.2, 0.2, 1), position=(0.5, -0.25, 0.5), color=color.black)

# UI
health_text = Text(text=f'HEALTH: {player.health}', position=(-0.85, -0.45), scale=2, color=color.green)
ammo_text = Text(text=f'AMMO: {player.ammo}', position=(0.7, -0.4), scale=2, color=color.yellow)
msg_text = Text(text='', position=(0, 0.3), origin=(0, 0), scale=2, color=color.red)
instruction_text = Text(text='WASD to Move | Left Click to Shoot | ESC to Quit', position=(0, -0.45), origin=(0, 0), scale=1.2, color=color.white)

# Enemies
enemies = []
class Enemy(Entity):
    def __init__(self, position=(0,1,0)):
        super().__init__(
            model='cube',
            position=position,
            scale=(1, 2, 1),
            color=color.red,
            collider='box'
        )
        self.health = 30
        self.speed = 4
        self.last_attack_time = 0
        # Eyes
        self.eyes = Entity(parent=self, model='cube', position=(0, 0.5, 0.4), scale=(0.8, 0.2, 0.2), color=color.black)

    def update(self):
        dist = distance_xz(self.position, player.position)
        if dist < 30:
            self.look_at_2d(player.position, 'y')
            self.position += self.forward * time.dt * self.speed
            
            if dist < 2:
                if player.health > 0 and time.time() - self.last_attack_time > 1.0:
                    self.last_attack_time = time.time()
                    player.health -= 10
                    health_text.text = f'HEALTH: {int(player.health)}'
                    flash_red()

def flash_red():
    window.color = color.red
    invoke(setattr, window, 'color', color.rgb(135, 206, 235), delay=0.1)

# Spawn Enemies
for _ in range(10):
    x = random.randint(-40, 40)
    z = random.randint(-40, 40)
    if distance((x,0,z), (0,0,0)) > 10:
        e = Enemy(position=(x, 1, z))
        enemies.append(e)

# Loot
loots = []
class Loot(Entity):
    def __init__(self, position, type):
        c = color.green
        if type == 'gold': c = color.gold
        elif type == 'ammo': c = color.gray
        
        super().__init__(
            model='cube',
            position=position,
            scale=(0.5, 0.5, 0.5),
            color=c,
            collider='box'
        )
        self.type = type
        self.picked_up = False

    def update(self):
        if self.picked_up: return
        
        self.rotation_y += 100 * time.dt
        
        if distance(self.position, player.position) < 2:
            self.picked_up = True
            self.collider = None # Disable collider immediately
            self.visible = False # Hide immediately
            
            if self.type == 'ammo':
                player.ammo += 20
                msg_text.text = 'Picked up Ammo'
            elif self.type == 'gold':
                player.inventory.append('Gold Duck')
                msg_text.text = 'GOT THE GOLD DUCK!'
            elif self.type == 'medkit':
                player.health = min(100, player.health + 50)
                health_text.text = f'HEALTH: {int(player.health)}'
                msg_text.text = 'Used Medkit'
            
            invoke(clear_msg, delay=2)
            ammo_text.text = f'AMMO: {player.ammo}'
            
            if self in loots:
                loots.remove(self)
            
            # Destroy with a small delay to ensure physics engine is done with it for this frame
            destroy(self, delay=0.1)

def clear_msg():
    msg_text.text = ''

# Spawn Loot
for _ in range(10):
    x = random.randint(-40, 40)
    z = random.randint(-40, 40)
    type = random.choice(['ammo', 'medkit', 'gold'])
    l = Loot(position=(x, 0.5, z), type=type)
    loots.append(l)

# Shooting
shoot_cooldown = 0

def shoot():
    global shoot_cooldown
    if player.ammo <= 0: return
    
    player.ammo -= 1
    ammo_text.text = f'AMMO: {player.ammo}'
    
    # Gun animation
    gun.position = (0.5, -0.2, 0.4)
    gun.animate_position((0.5, -0.25, 0.5), duration=0.1)
    
    # Visual muzzle flash
    gun.color = color.yellow
    invoke(setattr, gun, 'color', color.black, delay=0.05)
    
    # Raycast
    hit_info = raycast(camera.world_position, camera.forward, distance=100, ignore=(player, gun))
    if hit_info.hit:
        # Removed visual hit effect to prevent crashes
        # Entity(model='sphere', position=hit_info.world_point, scale=0.2, color=color.yellow, fade_out_duration=0.5)
        
        if hasattr(hit_info.entity, 'health'):
            e = hit_info.entity
            e.health -= 10
            e.color = color.white
            invoke(setattr, e, 'color', color.red, delay=0.1)
            
            if e.health <= 0:
                if e in enemies:
                    enemies.remove(e)
                
                # Safe destroy
                e.collider = None
                e.visible = False
                destroy(e, delay=0.1)
                
                if random.random() < 0.5:
                    Loot(e.position, 'gold')

def input(key):
    if key == 'escape':
        application.quit()

def update():
    global shoot_cooldown
    if player.health <= 0:
        msg_text.text = 'YOU DIED - GAME OVER'
        return

    # Shooting (Automatic / Hold to shoot)
    if shoot_cooldown > 0:
        shoot_cooldown -= time.dt
    
    if held_keys['left mouse'] and shoot_cooldown <= 0:
        shoot()
        shoot_cooldown = 0.2 # Fire rate

    # Movement
    dir = Vec3(0, 0, 0)
    if held_keys['w']: dir += player.forward
    if held_keys['s']: dir += player.back
    if held_keys['a']: dir += player.left
    if held_keys['d']: dir += player.right
    
    player.position += dir * time.dt * player.speed
    
    # Rotation
    player.rotation_y += mouse.velocity[0] * 40
    camera.rotation_x -= mouse.velocity[1] * 40
    camera.rotation_x = clamp(camera.rotation_x, -90, 90)

    # Extraction
    if distance_xz(player.position, extraction_zone.position) < 5:
        has_gold = 'Gold Duck' in player.inventory
        if has_gold:
            msg_text.text = 'EXTRACTION SUCCESSFUL!'
            msg_text.color = color.green
        else:
            msg_text.text = 'NEED GOLD DUCK TO EXTRACT!'

app.run()
