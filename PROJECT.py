
import pygame as pg
from OpenGL.GL import *
from OpenGL.GLU import *
from pygame.locals import *
import math as mm
import random
import os

# Dictionary to store sound effects
sounds = {}

# Initialize Pygame with OpenGL
pg.init()
display = (700, 700)
screen = pg.display.set_mode(display, DOUBLEBUF | OPENGL)
pg.display.set_caption("Shape Catcher")

# Define window dimensions for background drawing
WINDOW_WIDTH = 700
WINDOW_HEIGHT = 700

# Reset to 2D orthographic view
gluOrtho2D(-5, 5, -5, 5)
glDisable(GL_DEPTH_TEST)
glClearColor(0.25, 0.1, 0.25, 1)  # Purple-pink background color

# FIXME: I should try to use SysFont like in my Sounds.py file
# but this works for now
font = pg.font.Font(None, 30)
small_font = pg.font.Font(None, 20)

# Simple function to draw a textured quad
def draw_2d_quad(x, y, width, height, texture):
    """Draw a simple textured quad"""
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture)
    
    glBegin(GL_QUADS)
    glTexCoord2f(0, 0); glVertex2f(x, y)
    glTexCoord2f(1, 0); glVertex2f(x + width, y)
    glTexCoord2f(1, 1); glVertex2f(x + width, y + height)
    glTexCoord2f(0, 1); glVertex2f(x, y + height)
    glEnd()
    
    glDisable(GL_TEXTURE_2D)

def load_background():
    """Load background image"""
    global Img
    
    try:
        # Simple loading of background image
        Img = pg.image.load('super.jpg')
        print("Successfully loaded background image: super.jpg")
    except Exception as e:
        print(f"Error loading background image: {e}")
        Img = None

def draw_background():
    """Draw the background image"""
    if Img is None:
        return
    
    # Save current matrices
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, WINDOW_WIDTH, 0, WINDOW_HEIGHT)
    
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    # Temporarily disable depth test
    glDisable(GL_DEPTH_TEST)
    
    # Use the already loaded image
    texture = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    
    # Convert the pygame surface to a texture
    img_data = pg.image.tostring(Img, "RGBA", True)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, Img.get_width(), Img.get_height(), 
                 0, GL_RGBA, GL_UNSIGNED_BYTE, img_data)
    
    # Draw background quad
    draw_2d_quad(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT, texture)
    
    # Clean up
    glDeleteTextures([texture])
    
    # Restore matrices
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    
    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

def render_text(text, x, y, color=(255, 210, 230)):
    """Simple text rendering"""
    # This was hard to get right! Took me forever to figure out the matrices stuff
    text_surface = pg.Surface((font.size(text)[0] + 10, font.get_height() + 10), pg.SRCALPHA)
    text_surface.blit(font.render(text, True, color), (0, 0))
    text_data = pg.image.tostring(text_surface, "RGBA", True)

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, 700, 700, 0, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glRasterPos2f(x, y + font.get_height())
    glDrawPixels(text_surface.get_width(), text_surface.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, text_data)

    glDisable(GL_BLEND)
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

# Used the Line function from Line_P2.py but modified it
def Line(x1, y1, x2, y2, r, g, b):
    """Simple line drawing function"""
    glColor3f(r, g, b)
    glBegin(GL_LINES)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()

# Similar to my Circle.py but added gradient colors and rotation
def draw_circle(x, y, radius, num_segments=20, rotation=0):
    """Draw a simple circle"""
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(rotation, 0, 0, 1)  # Add rotation parameter
    
    # Draw filled circle with gradient
    glBegin(GL_TRIANGLE_FAN)
    glColor3f(1.0, 0.8, 0.9)  # Pink center
    glVertex2f(0, 0)  # Center point
    for i in range(num_segments + 1):
        angle = 2.0 * mm.pi * i / num_segments
        cx = radius * mm.cos(angle)
        cy = radius * mm.sin(angle)
        # Create gradient from pink to purple to pink
        if i % 3 == 0:
            glColor3f(1.0, 0.7, 0.85)  # Medium pink
        elif i % 3 == 1:
            glColor3f(1.0, 0.5, 0.8)  # Deeper pink
        else:
            glColor3f(0.9, 0.8, 1.0)  # Light purple-pink
        glVertex2f(cx, cy)
    glEnd()
    
    glPopMatrix()

# Based on Rectangle.py but with my own spin
def draw_rectangle(x, y, width, height, rotation=0):
    """Draw a simple rectangle"""
    half_width = width / 2
    half_height = height / 2
    
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(rotation, 0, 0, 1)  # Add rotation parameter
    
    glBegin(GL_QUADS)
    # Create rectangle with pink to purple gradient
    glColor3f(1.0, 0.7, 0.85)  # Top-left (medium pink)
    glVertex2f(-half_width, half_height)
    glColor3f(0.95, 0.65, 0.8)  # Top-right (deeper pink)
    glVertex2f(half_width, half_height)
    glColor3f(0.85, 0.5, 0.7)  # Bottom-right (dark pink)
    glVertex2f(half_width, -half_height)
    glColor3f(1.0, 0.75, 0.9)  # Bottom-left (light pink)
    glVertex2f(-half_width, -half_height)
    glEnd()
    
    glPopMatrix()

# Inspired by Triangle.py but added gradient coloring
def draw_triangle(x, y, size, rotation=0):
    """Draw a simple triangle"""
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(rotation, 0, 0, 1)  # Add rotation parameter
    
    glBegin(GL_TRIANGLES)
    glColor3f(1.0, 0.8, 0.9)  # Light pink
    glVertex2f(-size/2, -size/2)
    glColor3f(1.0, 0.5, 0.7)  # Hot pink
    glVertex2f(size/2, -size/2)
    glColor3f(1.0, 0.7, 0.85)  # Medium pink
    glVertex2f(0.0, size/2)
    glEnd()
    
    glPopMatrix()

# This was really tricky to get right! My own creation
def draw_star(x, y, size, rotation=0):
    """Draw a filled star shape using triangles"""
    outer_radius = size / 2
    inner_radius = outer_radius * 0.4
    
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(rotation, 0, 0, 1)  # Add rotation parameter
    
    # Draw filled star using triangle fan
    glBegin(GL_TRIANGLE_FAN)
    # Center point
    glColor3f(1.0, 0.7, 0.85)  # Medium pink center
    glVertex2f(0, 0)
    
    # Draw the star points
    points = []
    for i in range(10):
        # Use outer radius for the points of the star
        if i % 2 == 0:
            radius = outer_radius
            # Outer points colors - alternate between white-pink and pink
            if i % 4 == 0:
                glColor3f(1.0, 0.9, 0.95)  # Very light pink
            else:
                glColor3f(1.0, 0.5, 0.7)  # Hot pink
        # Use inner radius for the inner points
        else:
            radius = inner_radius
            glColor3f(1.0, 0.6, 0.8)  # Medium-bright pink for inner points
            
        angle = mm.pi / 2 + mm.pi * 2 * i / 10
        px = radius * mm.cos(angle)
        py = radius * mm.sin(angle)
        glVertex2f(px, py)
        points.append((px, py))
    
    # Add the first point again to close the shape
    glVertex2f(points[0][0], points[0][1])
    glEnd()
    
    glPopMatrix()

# My favorite power-up! Inspired by Circle (face).py smile but made it a heart
def draw_heart(x, y, size):
    """Draw a heart shape for extra life"""
    heart_size = size * 0.8
    
    glPushMatrix()
    glTranslatef(x, y, 0)
    
    # Draw filled heart
    glBegin(GL_TRIANGLE_FAN)
    glColor3f(1.0, 0.4, 0.6)  # Brighter pink heart
    
    # Center point
    glVertex2f(0, -heart_size * 0.2)
    
    # Create full heart shape using a cardioid-based formula
    steps = 30
    for i in range(steps + 1):
        angle = 2 * mm.pi * i / steps
        # This formula creates a better heart shape
        px = heart_size * (16 * mm.sin(angle) * mm.sin(angle) * mm.sin(angle)) / 16
        py = heart_size * (13 * mm.cos(angle) - 5 * mm.cos(2*angle) - 2 * mm.cos(3*angle) - mm.cos(4*angle)) / 16
        glVertex2f(px, py)
    
    glEnd()
    
    # Add a white highlight to make it look more 3D
    glBegin(GL_TRIANGLE_FAN)
    glColor3f(1.0, 1.0, 1.0)  # Pure white highlight
    
    # Smaller heart shape inside for highlight
    highlight_size = heart_size * 0.5
    
    glVertex2f(-highlight_size * 0.2, -highlight_size * 0.4)  # Offset center point
    for i in range(15):
        angle = mm.pi - mm.pi * i / 14
        px = highlight_size * mm.sin(angle) * mm.sin(angle) * mm.sin(angle)
        py = highlight_size * (13 * mm.cos(angle) - 5 * mm.cos(2*angle) - 2 * mm.cos(3*angle) - mm.cos(4*angle)) / 16
        glVertex2f(px, py * 0.6 - heart_size * 0.1)  # Adjust position
    
    glEnd()
    
    glPopMatrix()

# TODO: Add sound effects when collecting spikes - maybe from Sounds.py?
def draw_spike(x, y, size):
    """Draw a spike shape that reduces lives"""
    spike_size = size * 0.7
    
    glPushMatrix()
    glTranslatef(x, y, 0)
    
    # Draw filled spike with dark pink color
    glBegin(GL_TRIANGLES)
    glColor3f(0.8, 0.2, 0.5)  # Dark pink for danger
    
    # Draw 8 triangular spikes around a center
    for i in range(8):
        angle = mm.pi * 2 * i / 8
        angle2 = mm.pi * 2 * (i + 0.5) / 8
        
        # Center point
        glVertex2f(0, 0)
        # Outer point
        glVertex2f(spike_size * mm.cos(angle), spike_size * mm.sin(angle))
        # Next outer point at half angle
        glVertex2f(spike_size * 0.4 * mm.cos(angle2), spike_size * 0.4 * mm.sin(angle2))
    
    glEnd()
    
    glPopMatrix()

# Similar approach as Rectangle.py but simplified for the catcher
def draw_catcher(x, y, width, height):
    """Draw a simple catcher platform"""
    half_width = width / 2
    
    glPushMatrix()
    glTranslatef(x, y, 0)
    
    # Draw the platform body (rectangle)
    glBegin(GL_QUADS)
    glColor3f(1.0, 0.6, 0.8)  # Pink
    glVertex2f(-half_width, 0)
    glVertex2f(half_width, 0)
    glColor3f(0.9, 0.4, 0.7)  # Deeper pink
    glVertex2f(half_width, -height)
    glVertex2f(-half_width, -height)
    glEnd()
    
    glPopMatrix()

def init_sounds():
    """Load game sound effects"""
    try:
        pg.mixer.init()
        sound_files = {
            'catch': 'catch.wav',
            'Gain Life': 'Gain Life.wav',
            'gameover': 'Game Over 2.wav',
            'New Level': 'New Level.wav',
            'miss': 'miss.wav',
            'spike': 'spike.wav'
        }
        
        for name, path in sound_files.items():
            if os.path.exists(path):
                sounds[name] = pg.mixer.Sound(path)
                sounds[name].set_volume(0.7)
            else:
                print(f"Warning: Sound file {path} not found")
    except Exception as e:
        print(f"Error initializing sounds: {e}")

def play_sound(sound_name):
    """Play a sound by name"""
    if sound_name in sounds:
        try:
            sounds[sound_name].play()
        except Exception as e:
            print(f"Error playing sound: {e}")

def draw_pause_menu():
    """Draw a simple pause menu"""
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    glBegin(GL_QUADS)
    glColor4f(0.1, 0.05, 0.2, 0.7)  # Dark purple with transparency
    glVertex2f(-5, 5)
    glVertex2f(5, 5)
    glVertex2f(5, -5)
    glVertex2f(-5, -5)
    glEnd()
    
    render_text("PAUSED", 290, 200, (255, 200, 230))
    render_text("Press P to resume", 240, 260, (255, 180, 220))
    render_text("Press ESC to quit", 250, 320, (255, 180, 220))
    
    glDisable(GL_BLEND)

def draw_level_up_animation(level):
    """Draw a level up animation"""
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    glBegin(GL_QUADS)
    glColor4f(0.3, 0.1, 0.4, 0.8)  # Dark purple with transparency
    glVertex2f(-5, 5)
    glVertex2f(5, 5)
    glVertex2f(5, -5)
    glVertex2f(-5, -5)
    glEnd()
    
    render_text(f"LEVEL {level}!", 280, 250, (255, 240, 200))
    render_text("Get ready for a challenge!", 180, 300, (255, 200, 230))
    
    glDisable(GL_BLEND)
    
    # Update the display to show the level up message
    pg.display.flip()
    pg.time.wait(1000)  # Display the level up message for 1 second

# Old draw_points function I tried but didn't use
# def draw_points(points):
#     glPointSize(10)
#     glColor3f(1, 0.5, 0.7)
#     glBegin(GL_POINTS)
#     for x, y in points:
#         glVertex2f(x, y)
#     glEnd()

def game_loop():
    # Initialize game state
    paddle_x = 0
    paddle_width = 2.5
    paddle_height = 0.4
    paddle_y = -4.5
    
    # Game settings
    base_speed = 0.07  # Started with 0.05 but it was too slow!
    lives = 3
    score = 0
    
    # Level system
    level = 1
    level_target = 10  # Target score to reach the next level
    level_showing = False
    level_timer = 0
    level_show_duration = 60  # Frames to show level up message
    
    # Initialize difficulty parameters
    shape_speed = base_speed
    shape_size = 0.7
    heart_chance = 60  # Percentage chance of heart (vs spike)
    special_spawn_interval = 800
    
    # Initialize shape
    shape = {
        'type': random.randint(0, 3),  # 0=circle, 1=rectangle, 2=triangle, 3=star
        'x': random.uniform(-4, 4),
        'y': 4,
        'size': shape_size,
        'speed': shape_speed,
        'rotation': 0,  # Initial rotation angle
        'rotation_speed': random.uniform(1, 3) * (1 if random.random() > 0.5 else -1)  # Random rotation speed and direction
    }
    
    # Initialize special item
    special_item = {
        'active': False,
        'type': 0,  # 0=heart, 1=spike
        'x': 0,
        'y': 0,
        'size': shape_size * 0.8,
        'speed': shape_speed * 0.8
    }
    
    # Timers and spawn intervals
    special_timer = 0
    
    # Game state
    running = True
    game_paused = False
    game_over = False
    game_over_sound_played = False  # Track if game over sound has been played
    
    # my_debug_var = 0  # I was using this to test something
    
    # Main game loop
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_p:
                    game_paused = not game_paused
                elif event.key == pg.K_ESCAPE:
                    if game_paused:
                        game_paused = False
                        return False  # Exit game
                    else:
                        game_paused = True
                elif event.key == pg.K_SPACE and game_over:
                    return True  # Restart game
        
        keys = pg.key.get_pressed()
        
        # Skip updates if paused
        if not game_paused and not game_over:
            # Handle paddle movement - similar to Keyboard_P1.py but adapted for OpenGL
            paddle_speed = 0.1 + (level * 0.005)  # Increase paddle speed slightly with level
            if keys[pg.K_LEFT]:
                paddle_x = max(paddle_x - paddle_speed, -4)
            if keys[pg.K_RIGHT]:
                paddle_x = min(paddle_x + paddle_speed, 4)
            
            # Update shape position and rotation
            shape['y'] -= shape['speed']
            shape['rotation'] += shape['rotation_speed']  # Update rotation angle
            
            # Special item handling
            special_timer += 1
            if not special_item['active'] and special_timer >= special_spawn_interval:
                special_timer = 0
                special_item['active'] = True
                # Adjust heart vs spike probability based on level
                heart_roll = random.randint(1, 100)
                special_item['type'] = 0 if heart_roll <= heart_chance else 1
                special_item['x'] = random.uniform(-4, 4)
                special_item['y'] = 4
                special_item['speed'] = shape_speed * 0.8  # Special items move slightly slower
            
            if special_item['active']:
                # Update special item position
                special_item['y'] -= special_item['speed']
                
                # Check collision with paddle/catcher
                if (special_item['y'] <= paddle_y and 
                    paddle_x - paddle_width/2 <= special_item['x'] <= paddle_x + paddle_width/2):
                    
                    if special_item['type'] == 0:  # Heart - gain a life
                        lives = min(lives + 1, 5)  # Maximum 5 lives
                        # Play gain life sound
                        play_sound('Gain Life')
                    else:  # Spike - lose a life
                        lives -= 1
                        # Play spike sound
                        play_sound('spike')
                        if lives <= 0:
                            game_over = True
                            if not game_over_sound_played:
                                # Play game over sound
                                play_sound('gameover')
                                game_over_sound_played = True
                    
                    # Deactivate special item
                    special_item['active'] = False
                
                # If special item falls below screen, deactivate it
                if special_item['y'] < -5:
                    special_item['active'] = False
            
            # Simple collision detection for regular shapes
            if (shape['y'] - shape['size']/2 <= paddle_y and 
                paddle_x - paddle_width/2 <= shape['x'] <= paddle_x + paddle_width/2):
                
                # Score a point
                score += 1
                
                # Play catch sound
                play_sound('catch')
                
                # Check if level target reached
                if score >= level_target:
                    level += 1
                    level_showing = True
                    level_timer = 0
                    
                    # Update level target
                    level_target += 10 + (level * 2)  # Increase target by more each level
                    
                    # Increase difficulty for the next level
                    shape_speed = base_speed + (level * 0.01)  # Speed increases with level
                    paddle_width = max(2.5 - (level * 0.1), 1.2)  # Shrink paddle with level
                    heart_chance = max(60 - (level * 3), 30)  # Reduce heart chance with level
                    special_spawn_interval = max(800 - (level * 30), 400)  # Increase special item frequency
                    
                    # Play level up sound
                    play_sound('New Level')
                    
                    # Play level up animation
                    draw_level_up_animation(level)
                
                # Create new shape with random rotation speed
                shape = {
                    'type': random.randint(0, 3),
                    'x': random.uniform(-4, 4),
                    'y': 4,
                    'size': shape_size,
                    'speed': shape_speed,
                    'rotation': 0,
                    'rotation_speed': random.uniform(1, 3) * (1 if random.random() > 0.5 else -1)  # Random rotation speed and direction
                }
            
            # If shape falls below screen, lose a life
            if shape['y'] < -5:
                lives -= 1
                # Play miss sound
                play_sound('miss')
                
                # Create new shape with random rotation speed
                shape = {
                    'type': random.randint(0, 3),
                    'x': random.uniform(-4, 4),
                    'y': 4,
                    'size': shape_size,
                    'speed': shape_speed,
                    'rotation': 0,
                    'rotation_speed': random.uniform(1, 3) * (1 if random.random() > 0.5 else -1)  # Random rotation speed and direction
                }
                
                # Check if all lives are lost
                if lives <= 0:
                    game_over = True
                    if not game_over_sound_played:
                        # Play game over sound
                        play_sound('gameover')
                        game_over_sound_played = True
            
            # Level up message timer
            if level_showing:
                level_timer += 1
                if level_timer >= level_show_duration:
                    level_showing = False
        
        # Clear the screen
        glClear(GL_COLOR_BUFFER_BIT)
        
        # Draw background if available
        try:
            draw_background()
        except Exception as e:
            # Silently fail if background cannot be drawn
            pass
        
        # Reset to game coordinates after drawing background
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluOrtho2D(-5, 5, -5, 5)
        
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        if not game_over:
            # Draw catcher
            draw_catcher(paddle_x, paddle_y, paddle_width, paddle_height)
            
            # Draw the current shape with rotation
            if shape['type'] == 0:  # Circle
                draw_circle(shape['x'], shape['y'], shape['size']/2, 20, shape['rotation'])
            elif shape['type'] == 1:  # Rectangle
                draw_rectangle(shape['x'], shape['y'], shape['size']*1.5, shape['size']*1.2, shape['rotation'])
            elif shape['type'] == 2:  # Triangle
                draw_triangle(shape['x'], shape['y'], shape['size']*1.3, shape['rotation'])
            elif shape['type'] == 3:  # Star
                draw_star(shape['x'], shape['y'], shape['size']*1.2, shape['rotation'])
            
            # Draw special item if active (no rotation for these)
            if special_item['active']:
                if special_item['type'] == 0:  # Heart
                    draw_heart(special_item['x'], special_item['y'], special_item['size'])
                else:  # Spike
                    draw_spike(special_item['x'], special_item['y'], special_item['size'])
        
        # Display score, level and lives - similar to import pygame as pg.py
        render_text(f"Score: {score}/{level_target}", 20, 20)
        render_text(f"Level: {level}", 20, 60)
        render_text(f"Lives: {lives}", 20, 100)
        
        # Show level progression
        progress_percent = min(score / level_target, 1.0) if level_target > 0 else 0
        glBegin(GL_QUADS)
        # Progress bar background
        glColor3f(0.3, 0.1, 0.3)
        glVertex2f(-4.5, -4.8)
        glVertex2f(4.5, -4.8)
        glVertex2f(4.5, -4.9)
        glVertex2f(-4.5, -4.9)
        
        # Progress bar fill
        glColor3f(1.0, 0.5, 0.8)
        glVertex2f(-4.5, -4.8)
        glVertex2f(-4.5 + 9 * progress_percent, -4.8)
        glVertex2f(-4.5 + 9 * progress_percent, -4.9)
        glVertex2f(-4.5, -4.9)
        glEnd()
        
        if level_showing:
            # Draw level up message
            glEnable(GL_BLEND)
            glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
            
            glBegin(GL_QUADS)
            glColor4f(0.3, 0.1, 0.4, 0.8)  # Dark purple with transparency
            glVertex2f(-2, 1)
            glVertex2f(2, 1)
            glVertex2f(2, -1)
            glVertex2f(-2, -1)
            glEnd()
            
            render_text(f"LEVEL {level}!", 280, 250, (255, 240, 200))
            render_text("Get ready for a challenge!", 180, 300, (255, 200, 230))
            
            glDisable(GL_BLEND)
        
        if game_over:
            render_text("GAME OVER", 250, 300, (255, 150, 200))
            render_text("Press SPACE to restart", 200, 350, (255, 180, 220))
            render_text("Press ESC to quit", 230, 400, (255, 210, 230))
            
            # Show final score and level
            render_text(f"Final Score: {score}", 250, 200, (255, 200, 230))
            render_text(f"Level Reached: {level}", 230, 250, (255, 200, 230))
            
            if keys[pg.K_SPACE]:
                return True  # Restart game
            if keys[pg.K_ESCAPE]:
                return False  # Exit game
        
        if game_paused:
            draw_pause_menu()
        
        # Update the display
        pg.display.flip()
        pg.time.wait(10)
    
    return False

# I tried this method first but the other loop worked better
# def main():
#    while True:
#        if not game_loop():
#            break
# main()

# Main game loop
try:
    # Load the background image before starting the game
    load_background()
    
    # Initialize sound effects
    init_sounds()
    
    # Main game loop
    while True:
        if not game_loop():
            break
except Exception as e:
    print(f"Error in game: {e}")
finally:
    pg.quit()
    print("Game exited. Thanks for playing!")
