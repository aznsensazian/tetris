import pygame
import random
import sys
import math
import numpy as np

# Initialize Pygame
pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

# Constants
GRID_WIDTH = 10
GRID_HEIGHT = 20
CELL_SIZE = 30
GRID_X_OFFSET = 50
GRID_Y_OFFSET = 50

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)
RED = (255, 0, 0)
GRAY = (128, 128, 128)

# Screen dimensions
SCREEN_WIDTH = GRID_WIDTH * CELL_SIZE + 2 * GRID_X_OFFSET + 200
SCREEN_HEIGHT = GRID_HEIGHT * CELL_SIZE + 2 * GRID_Y_OFFSET

# Tetris pieces (shapes)
PIECES = [
    # I piece
    [['.....',
      '..#..',
      '..#..',
      '..#..',
      '..#..'],
     ['.....',
      '.....',
      '####.',
      '.....',
      '.....']],
    
    # O piece
    [['.....',
      '.....',
      '.##..',
      '.##..',
      '.....']],
    
    # T piece
    [['.....',
      '.....',
      '.#...',
      '###..',
      '.....'],
     ['.....',
      '.....',
      '.#...',
      '.##..',
      '.#...'],
     ['.....',
      '.....',
      '.....',
      '###..',
      '.#...'],
     ['.....',
      '.....',
      '.#...',
      '##...',
      '.#...']],
    
    # S piece
    [['.....',
      '.....',
      '.##..',
      '##...',
      '.....'],
     ['.....',
      '.#...',
      '.##..',
      '..#..',
      '.....']],
    
    # Z piece
    [['.....',
      '.....',
      '##...',
      '.##..',
      '.....'],
     ['.....',
      '..#..',
      '.##..',
      '.#...',
      '.....']],
    
    # J piece
    [['.....',
      '.....',
      '.#...',
      '.#...',
      '##...'],
     ['.....',
      '.....',
      '###..',
      '#....',
      '.....'],
     ['.....',
      '.....',
      '.##..',
      '.#...',
      '.#...'],
     ['.....',
      '.....',
      '..#..',
      '###..',
      '.....']],
    
    # L piece
    [['.....',
      '.....',
      '.#...',
      '.#...',
      '.##..'],
     ['.....',
      '.....',
      '.#...',
      '###..',
      '.....'],
     ['.....',
      '.....',
      '##...',
      '.#...',
      '.#...'],
     ['.....',
      '.....',
      '.....',
      '###..',
      '.#...']]
]

PIECE_COLORS = [CYAN, YELLOW, PURPLE, GREEN, RED, BLUE, ORANGE]

# Sound generation function
def generate_tone(frequency, duration, sample_rate=22050):
    """Generate a simple tone for sound effects"""
    frames = int(duration * sample_rate)
    arr = np.zeros((frames, 2), dtype=np.int16)
    for i in range(frames):
        time = float(i) / sample_rate
        wave = 4096 * math.sin(frequency * 2 * math.pi * time)
        arr[i] = [int(wave), int(wave)]
    sound = pygame.sndarray.make_sound(arr)
    return sound

def play_line_clear_sound(lines_cleared):
    """Play different sounds based on number of lines cleared"""
    try:
        if lines_cleared == 1:
            # Single line clear - simple beep
            sound = generate_tone(800, 0.2)
            sound.play()
        elif lines_cleared == 2:
            # Double line clear - ascending tones
            sound1 = generate_tone(600, 0.15)
            sound2 = generate_tone(800, 0.15)
            sound1.play()
            pygame.time.wait(150)
            sound2.play()
        elif lines_cleared == 3:
            # Triple line clear - chord
            sound1 = generate_tone(500, 0.2)
            sound2 = generate_tone(650, 0.2)
            sound3 = generate_tone(800, 0.2)
            sound1.play()
            pygame.time.wait(50)
            sound2.play()
            pygame.time.wait(50)
            sound3.play()
        elif lines_cleared == 4:
            # Tetris (4 lines) - special sound
            sound1 = generate_tone(400, 0.1)
            sound2 = generate_tone(500, 0.1)
            sound3 = generate_tone(600, 0.1)
            sound4 = generate_tone(800, 0.2)
            sound1.play()
            pygame.time.wait(100)
            sound2.play()
            pygame.time.wait(100)
            sound3.play()
            pygame.time.wait(100)
            sound4.play()
    except Exception as e:
        # If sound generation fails, just continue silently
        print(f"Sound error: {e}")
        pass

def generate_background_music():
    """Generate a relaxing background melody"""
    try:
        # Create a single longer melody sound
        melody_notes = [523, 659, 784, 659, 523, 440, 523, 659]  # C5, E5, G5, E5, C5, A4, C5, E5
        note_duration = 0.5  # Half second per note
        total_duration = len(melody_notes) * note_duration
        
        # Create a single sound with the entire melody
        frames = int(total_duration * 22050)
        arr = np.zeros((frames, 2), dtype=np.int16)
        
        for i, note in enumerate(melody_notes):
            start_frame = int(i * note_duration * 22050)
            end_frame = int((i + 1) * note_duration * 22050)
            
            for frame in range(start_frame, min(end_frame, frames)):
                time = float(frame) / 22050
                wave = 2048 * math.sin(note * 2 * math.pi * time)  # Reduced volume
                arr[frame] = [int(wave), int(wave)]
        
        sound = pygame.sndarray.make_sound(arr)
        return sound
    except Exception as e:
        print(f"Background music error: {e}")
        return None

def play_background_music():
    """Play the background music in a loop"""
    try:
        melody_sounds = generate_background_music()
        if melody_sounds:
            # Play melody in a loop
            for sound in melody_sounds:
                sound.play()
                pygame.time.wait(int(melody_sounds[0].get_length() * 1000))
    except Exception as e:
        print(f"Background music playback error: {e}")
        pass

class Piece:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        piece_index = random.randint(0, len(PIECES) - 1)
        self.shape = PIECES[piece_index]
        self.color = PIECE_COLORS[piece_index]
        self.rotation = 0
    
    def get_rotated_shape(self):
        return self.shape[self.rotation % len(self.shape)]
    
    def get_cells(self):
        cells = []
        shape = self.get_rotated_shape()
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell == '#':
                    cells.append((self.x + j, self.y + i))
        return cells

class TetrisGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Tetris")
        self.clock = pygame.time.Clock()
        self.grid = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.get_new_piece()
        self.next_piece = self.get_new_piece()
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.fall_time = 0
        self.fall_speed = 500  # milliseconds
        self.font = pygame.font.Font(None, 36)
        self.game_over = False
        
        # Key repeat timing
        self.key_repeat_delay = 200  # milliseconds before key starts repeating
        self.key_repeat_rate = 100   # milliseconds between repeats
        self.rotation_repeat_delay = 500  # milliseconds before rotation starts repeating
        self.rotation_repeat_rate = 200   # milliseconds between rotation repeats
        self.fast_drop_rate = 50     # milliseconds between fast drops (faster than normal)
        self.key_times = {}  # Track when each key was first pressed
        self.last_key_action = {}  # Track last time each key action was performed
        
        # Background music
        self.background_music_enabled = True
        self.music_timer = 0
        self.music_interval = 4000  # Play music every 4 seconds
        self.melody_sound = generate_background_music()
        
    def get_new_piece(self):
        return Piece(GRID_WIDTH // 2 - 2, 0)
    
    def is_valid_position(self, piece, dx=0, dy=0, rotation=None):
        if rotation is None:
            rotation = piece.rotation
        
        shape = piece.shape[rotation % len(piece.shape)]
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell == '#':
                    x = piece.x + j + dx
                    y = piece.y + i + dy
                    
                    # Check boundaries
                    if x < 0 or x >= GRID_WIDTH or y >= GRID_HEIGHT:
                        return False
                    
                    # Check collision with existing pieces
                    if y >= 0 and self.grid[y][x] != BLACK:
                        return False
        
        return True
    
    def place_piece(self, piece):
        cells = piece.get_cells()
        for x, y in cells:
            if y >= 0:
                self.grid[y][x] = piece.color
    
    def clear_lines(self):
        lines_to_clear = []
        for i, row in enumerate(self.grid):
            if all(cell != BLACK for cell in row):
                lines_to_clear.append(i)
        
        for line in lines_to_clear:
            del self.grid[line]
            self.grid.insert(0, [BLACK for _ in range(GRID_WIDTH)])
        
        if lines_to_clear:
            self.lines_cleared += len(lines_to_clear)
            self.score += len(lines_to_clear) * 100 * self.level
            self.level = self.lines_cleared // 10 + 1
            self.fall_speed = max(50, 500 - (self.level - 1) * 50)
            # Play sound effect for line clear
            play_line_clear_sound(len(lines_to_clear))
    
    def move_piece(self, dx, dy):
        if self.is_valid_position(self.current_piece, dx, dy):
            self.current_piece.x += dx
            self.current_piece.y += dy
            return True
        return False
    
    def rotate_piece(self):
        new_rotation = (self.current_piece.rotation + 1) % len(self.current_piece.shape)
        if self.is_valid_position(self.current_piece, rotation=new_rotation):
            self.current_piece.rotation = new_rotation
            return True
        return False
    
    def drop_piece(self):
        if not self.move_piece(0, 1):
            self.place_piece(self.current_piece)
            self.clear_lines()
            self.current_piece = self.next_piece
            self.next_piece = self.get_new_piece()
            
            # Check game over
            if not self.is_valid_position(self.current_piece):
                self.game_over = True
    
    def handle_input(self):
        current_time = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()
        
        # Handle left movement
        if keys[pygame.K_LEFT]:
            if pygame.K_LEFT not in self.key_times:
                self.key_times[pygame.K_LEFT] = current_time
                self.last_key_action[pygame.K_LEFT] = current_time
                self.move_piece(-1, 0)
            elif current_time - self.last_key_action[pygame.K_LEFT] >= self.key_repeat_rate:
                self.last_key_action[pygame.K_LEFT] = current_time
                self.move_piece(-1, 0)
        else:
            if pygame.K_LEFT in self.key_times:
                del self.key_times[pygame.K_LEFT]
                del self.last_key_action[pygame.K_LEFT]
        
        # Handle right movement
        if keys[pygame.K_RIGHT]:
            if pygame.K_RIGHT not in self.key_times:
                self.key_times[pygame.K_RIGHT] = current_time
                self.last_key_action[pygame.K_RIGHT] = current_time
                self.move_piece(1, 0)
            elif current_time - self.last_key_action[pygame.K_RIGHT] >= self.key_repeat_rate:
                self.last_key_action[pygame.K_RIGHT] = current_time
                self.move_piece(1, 0)
        else:
            if pygame.K_RIGHT in self.key_times:
                del self.key_times[pygame.K_RIGHT]
                del self.last_key_action[pygame.K_RIGHT]
        
        # Handle down movement (fast soft drop)
        if keys[pygame.K_DOWN]:
            if pygame.K_DOWN not in self.key_times:
                self.key_times[pygame.K_DOWN] = current_time
                self.last_key_action[pygame.K_DOWN] = current_time
                # First press: soft drop
                self.move_piece(0, 1)
            elif current_time - self.last_key_action[pygame.K_DOWN] >= self.fast_drop_rate:
                self.last_key_action[pygame.K_DOWN] = current_time
                # Fast soft drop when held down
                self.move_piece(0, 1)
        else:
            if pygame.K_DOWN in self.key_times:
                del self.key_times[pygame.K_DOWN]
                del self.last_key_action[pygame.K_DOWN]
        
        # Handle rotation (up key) - less sensitive
        if keys[pygame.K_UP]:
            if pygame.K_UP not in self.key_times:
                self.key_times[pygame.K_UP] = current_time
                self.last_key_action[pygame.K_UP] = current_time
                self.rotate_piece()
            elif current_time - self.last_key_action[pygame.K_UP] >= self.rotation_repeat_rate:
                self.last_key_action[pygame.K_UP] = current_time
                self.rotate_piece()
        else:
            if pygame.K_UP in self.key_times:
                del self.key_times[pygame.K_UP]
                del self.last_key_action[pygame.K_UP]
        
        # Handle space (hard drop) - only trigger once per press
        if keys[pygame.K_SPACE]:
            if pygame.K_SPACE not in self.key_times:
                self.key_times[pygame.K_SPACE] = current_time
                # Hard drop
                while self.move_piece(0, 1):
                    pass
                self.drop_piece()
        else:
            if pygame.K_SPACE in self.key_times:
                del self.key_times[pygame.K_SPACE]
        
        # Handle M key (music toggle) - only trigger once per press
        if keys[pygame.K_m]:
            if pygame.K_m not in self.key_times:
                self.key_times[pygame.K_m] = current_time
                self.background_music_enabled = not self.background_music_enabled
        else:
            if pygame.K_m in self.key_times:
                del self.key_times[pygame.K_m]
    
    def update(self, dt):
        if self.game_over:
            return
        
        self.fall_time += dt
        if self.fall_time >= self.fall_speed:
            self.drop_piece()
            self.fall_time = 0
        
        # Background music (non-blocking)
        if self.background_music_enabled and self.melody_sound:
            self.music_timer += dt
            if self.music_timer >= self.music_interval:
                self.music_timer = 0
                # Play background music without blocking
                try:
                    self.melody_sound.play()
                except:
                    pass
    
    def draw_grid(self):
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                rect = pygame.Rect(
                    GRID_X_OFFSET + x * CELL_SIZE,
                    GRID_Y_OFFSET + y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )
                pygame.draw.rect(self.screen, self.grid[y][x], rect)
                pygame.draw.rect(self.screen, WHITE, rect, 1)
    
    def draw_piece(self, piece):
        cells = piece.get_cells()
        for x, y in cells:
            if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
                rect = pygame.Rect(
                    GRID_X_OFFSET + x * CELL_SIZE,
                    GRID_Y_OFFSET + y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )
                pygame.draw.rect(self.screen, piece.color, rect)
                pygame.draw.rect(self.screen, WHITE, rect, 1)
    
    def draw_next_piece(self):
        # Draw next piece preview
        next_x = GRID_X_OFFSET + GRID_WIDTH * CELL_SIZE + 20
        next_y = GRID_Y_OFFSET + 50
        
        # Draw background
        preview_rect = pygame.Rect(next_x, next_y, 120, 120)
        pygame.draw.rect(self.screen, BLACK, preview_rect)
        pygame.draw.rect(self.screen, WHITE, preview_rect, 2)
        
        # Draw "Next" label
        next_text = self.font.render("Next:", True, WHITE)
        self.screen.blit(next_text, (next_x, next_y - 30))
        
        # Draw next piece
        shape = self.next_piece.get_rotated_shape()
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell == '#':
                    rect = pygame.Rect(
                        next_x + 10 + j * 20,
                        next_y + 10 + i * 20,
                        20,
                        20
                    )
                    pygame.draw.rect(self.screen, self.next_piece.color, rect)
                    pygame.draw.rect(self.screen, WHITE, rect, 1)
    
    def draw_info(self):
        info_x = GRID_X_OFFSET + GRID_WIDTH * CELL_SIZE + 20
        info_y = GRID_Y_OFFSET + 200
        
        # Score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (info_x, info_y))
        
        # Level
        level_text = self.font.render(f"Level: {self.level}", True, WHITE)
        self.screen.blit(level_text, (info_x, info_y + 40))
        
        # Lines
        lines_text = self.font.render(f"Lines: {self.lines_cleared}", True, WHITE)
        self.screen.blit(lines_text, (info_x, info_y + 80))
        
        # Music status
        music_status = "ON" if self.background_music_enabled else "OFF"
        music_text = self.font.render(f"Music: {music_status}", True, WHITE)
        self.screen.blit(music_text, (info_x, info_y + 120))
        
        # Controls
        controls_y = info_y + 160
        controls = [
            "Controls:",
            "← → Move",
            "↓ Fast drop",
            "↑ Rotate",
            "Space Hard drop",
            "M Music toggle"
        ]
        
        for i, control in enumerate(controls):
            color = WHITE if i == 0 else GRAY
            control_text = pygame.font.Font(None, 24).render(control, True, color)
            self.screen.blit(control_text, (info_x, controls_y + i * 25))
    
    def draw_game_over(self):
        if self.game_over:
            # Draw semi-transparent overlay
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(128)
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0, 0))
            
            # Draw game over text
            game_over_text = self.font.render("GAME OVER", True, WHITE)
            restart_text = pygame.font.Font(None, 24).render("Press R to restart", True, WHITE)
            
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
            
            self.screen.blit(game_over_text, text_rect)
            self.screen.blit(restart_text, restart_rect)
    
    def restart_game(self):
        self.grid = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.get_new_piece()
        self.next_piece = self.get_new_piece()
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.fall_time = 0
        self.fall_speed = 500
        self.game_over = False
        self.key_times = {}
        self.last_key_action = {}
    
    def draw(self):
        self.screen.fill(BLACK)
        
        self.draw_grid()
        self.draw_piece(self.current_piece)
        self.draw_next_piece()
        self.draw_info()
        self.draw_game_over()
        
        pygame.display.flip()
    
    def run(self):
        running = True
        last_time = pygame.time.get_ticks()
        
        while running:
            current_time = pygame.time.get_ticks()
            dt = current_time - last_time
            last_time = current_time
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and self.game_over:
                        self.restart_game()
            
            if not self.game_over:
                self.handle_input()
            
            self.update(dt)
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = TetrisGame()
    game.run()
