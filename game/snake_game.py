import pygame
import sys
import random
import config
from utils.helpers import draw_text, load_high_score, save_high_score

class SnakeGame:
    def __init__(self):
        # 初始化 Pygame
        pygame.init()
        
        # 屏幕设置
        self.screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        pygame.display.set_caption('贪吃蛇游戏 - Snake Game')
        self.clock = pygame.time.Clock()
        
        # 字体初始化 (需在pygame.init()之后)
        # 使用支持中文的字体，如 SimHei (黑体) 或 Microsoft YaHei
        font_name = "simhei" 
        self.font_style = pygame.font.SysFont(font_name, 25)
        self.score_font = pygame.font.SysFont(font_name, 35)
        self.title_font = pygame.font.SysFont(font_name, 50)

        self.running = True
        self.state = "MENU" # Initial state
        self.score = 0
        self.high_score = load_high_score()
        
        # 游戏设置
        self.snake_color = config.GREEN
        self.snake_color_name = "Green"
        self.colors = [
            ("Green", config.GREEN),
            ("Blue", config.BLUE),
            ("Red", config.RED),
            ("Yellow", config.YELLOW),
            ("White", config.WHITE),
            ("Purple", config.PURPLE),
            ("Orange", config.ORANGE),
            ("Cyan", config.CYAN)
        ]
        self.color_index = 0
        
        # Difficulty (Snake Speed - Moves per Second)
        self.snake_speed = 10 # Default speed
        self.clock_fps = 60 # Screen refresh rate
        
        # Screen Resolution
        self.current_width = config.SCREEN_WIDTH
        self.current_height = config.SCREEN_HEIGHT
        self.resolutions = [
            (640, 480),
            (800, 600),
            (1024, 768),
            (1280, 720)
        ]
        self.res_index = 1 # Default to 800x600

        # 蛇的属性
        self.snake_block = config.BLOCK_SIZE
        self.x1 = self.current_width / 2
        self.y1 = self.current_height / 2
        self.x1_change = 0
        self.y1_change = 0
        self.snake_List = []
        self.Length_of_snake = 1
        
        # 食物位置
        self.foodx = round(random.randrange(0, self.current_width - config.BLOCK_SIZE) / 20.0) * 20.0
        self.foody = round(random.randrange(0, self.current_height - config.BLOCK_SIZE) / 20.0) * 20.0

    def reset_game(self):
        self.score = 0
        self.x1 = self.current_width / 2
        self.y1 = self.current_height / 2
        self.x1_change = 0
        self.y1_change = 0
        self.snake_List = []
        self.Length_of_snake = 1
        self.foodx = round(random.randrange(0, self.current_width - config.BLOCK_SIZE) / 20.0) * 20.0
        self.foody = round(random.randrange(0, self.current_height - config.BLOCK_SIZE) / 20.0) * 20.0

    def run(self):
        while self.running:
            if self.state == "MENU":
                self.main_menu()
            elif self.state == "GAME":
                self.game_loop()
            elif self.state == "SETTINGS":
                self.settings_menu()
            elif self.state == "LEADERBOARD":
                self.leaderboard_menu()
            elif self.state == "PAUSE":
                self.pause_menu()
            elif self.state == "GAMEOVER":
                self.game_over_screen()
        
        pygame.quit()
        sys.exit()

    def main_menu(self):
        menu_running = True
        while menu_running:
            self.screen.fill(config.BLACK)
            draw_text("贪吃蛇大作战", self.title_font, config.GREEN, self.screen, self.current_width/2, self.current_height/4)
            
            # Buttons
            btn_start = pygame.Rect(self.current_width/2 - 100, self.current_height/2 - 50, 200, 50)
            btn_settings = pygame.Rect(self.current_width/2 - 100, self.current_height/2 + 20, 200, 50)
            btn_leaderboard = pygame.Rect(self.current_width/2 - 100, self.current_height/2 + 90, 200, 50)
            
            pygame.draw.rect(self.screen, config.BLUE, btn_start)
            pygame.draw.rect(self.screen, config.YELLOW, btn_settings)
            pygame.draw.rect(self.screen, config.RED, btn_leaderboard)
            
            draw_text("开始游戏", self.font_style, config.WHITE, self.screen, btn_start.centerx, btn_start.centery)
            draw_text("设置", self.font_style, config.BLACK, self.screen, btn_settings.centerx, btn_settings.centery)
            draw_text("排行榜", self.font_style, config.WHITE, self.screen, btn_leaderboard.centerx, btn_leaderboard.centery)
            
            pygame.display.update()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    menu_running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    if btn_start.collidepoint(mouse_pos):
                        self.state = "GAME"
                        self.reset_game()
                        menu_running = False
                    elif btn_settings.collidepoint(mouse_pos):
                        self.state = "SETTINGS"
                        menu_running = False
                    elif btn_leaderboard.collidepoint(mouse_pos):
                        self.state = "LEADERBOARD"
                        menu_running = False

    def game_loop(self):
        game_active = True
        last_move_time = pygame.time.get_ticks()
        
        while game_active:
            current_time = pygame.time.get_ticks()
            # Calculate time between moves based on speed (FPS logic converted to ms per move)
            # Avoid division by zero
            move_interval = 1000 / max(1, self.snake_speed)

            # --- Event Handling ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    game_active = False
                if event.type == pygame.KEYDOWN:
                    # Prevent 180 degree turns - check current direction against new input
                    # Note: This simple check might still allow fast double key presses to reverse.
                    # A more robust way is to store intended direction and apply it on move update.
                    if event.key == pygame.K_LEFT and self.x1_change == 0:
                        self.x1_change = -config.BLOCK_SIZE
                        self.y1_change = 0
                    elif event.key == pygame.K_RIGHT and self.x1_change == 0:
                        self.x1_change = config.BLOCK_SIZE
                        self.y1_change = 0
                    elif event.key == pygame.K_UP and self.y1_change == 0:
                        self.y1_change = -config.BLOCK_SIZE
                        self.x1_change = 0
                    elif event.key == pygame.K_DOWN and self.y1_change == 0:
                        self.y1_change = config.BLOCK_SIZE
                        self.x1_change = 0
                    elif event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                        self.state = "PAUSE"
                        game_active = False
            
            if not game_active:
                break

            # --- Game Logic Update ---
            if current_time - last_move_time >= move_interval:
                last_move_time = current_time

                # 移动逻辑
                if self.x1 >= self.current_width or self.x1 < 0 or self.y1 >= self.current_height or self.y1 < 0:
                    self.state = "GAMEOVER"
                    game_active = False
                
                self.x1 += self.x1_change
                self.y1 += self.y1_change
                
                # 吃食物
                if self.x1 == self.foodx and self.y1 == self.foody:
                    self.foodx = round(random.randrange(0, self.current_width - config.BLOCK_SIZE) / 20.0) * 20.0
                    self.foody = round(random.randrange(0, self.current_height - config.BLOCK_SIZE) / 20.0) * 20.0
                    self.Length_of_snake += 1
                    self.score += 1

                # 蛇身逻辑
                snake_Head = []
                snake_Head.append(self.x1)
                snake_Head.append(self.y1)
                self.snake_List.append(snake_Head)
                
                if len(self.snake_List) > self.Length_of_snake:
                    del self.snake_List[0]

                for x in self.snake_List[:-1]:
                    if x == snake_Head:
                        self.state = "GAMEOVER"
                        game_active = False
            
            # --- Rendering ---
            self.screen.fill(config.BLACK)
            
            # 画食物
            pygame.draw.rect(self.screen, config.RED, [self.foodx, self.foody, config.BLOCK_SIZE, config.BLOCK_SIZE])
            
            # 画蛇
            self.draw_snake(self.snake_List)
            self.display_score(self.Length_of_snake - 1)

            pygame.display.update()

            self.clock.tick(self.clock_fps) # Run loop at 60 FPS for smooth input/rendering outside of logic ticks
    
    def draw_snake(self, snake_list):
        for x in snake_list:
            pygame.draw.rect(self.screen, self.snake_color, [x[0], x[1], config.BLOCK_SIZE, config.BLOCK_SIZE])

    def display_score(self, current_score):
        value = self.score_font.render("Score: " + str(current_score), True, config.YELLOW)
        self.screen.blit(value, [0, 0])

    def pause_menu(self):
        pause = True
        while pause:
            self.screen.fill(config.BLUE) # Just a different background to distinguish
            draw_text("暂停", self.title_font, config.WHITE, self.screen, self.current_width/2, self.current_height/3, align="center")
            
            # Button definitions
            btn_resume = pygame.Rect(self.current_width/2 - 100, self.current_height/2 - 30, 200, 50)
            btn_menu = pygame.Rect(self.current_width/2 - 100, self.current_height/2 + 40, 200, 50)
            
            # Draw buttons
            pygame.draw.rect(self.screen, config.GREEN, btn_resume)
            pygame.draw.rect(self.screen, config.RED, btn_menu)
            
            # Draw button text
            draw_text("继续游戏", self.font_style, config.BLACK, self.screen, btn_resume.centerx, btn_resume.centery, align="center")
            draw_text("主菜单", self.font_style, config.WHITE, self.screen, btn_menu.centerx, btn_menu.centery, align="center")
            
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pause = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE: # Allow toggling back with ESC
                        self.state = "GAME"
                        pause = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if btn_resume.collidepoint(pos):
                        self.state = "GAME"
                        pause = False
                    elif btn_menu.collidepoint(pos):
                        self.state = "MENU"
                        pause = False

    def game_over_screen(self):
        save_high_score(self.Length_of_snake - 1)
        over = True
        while over:
            self.screen.fill(config.BLACK)
            draw_text("GAME OVER", self.title_font, config.RED, self.screen, self.current_width/2, self.current_height/3)
            draw_text(f"最终得分: {self.Length_of_snake - 1}", self.font_style, config.WHITE, self.screen, self.current_width/2, self.current_height/2 - 50)
            
            btn_play_again = pygame.Rect(self.current_width/2 - 100, self.current_height/2 + 20, 200, 50)
            btn_menu = pygame.Rect(self.current_width/2 - 100, self.current_height/2 + 90, 200, 50)
            
            pygame.draw.rect(self.screen, config.GREEN, btn_play_again)
            pygame.draw.rect(self.screen, config.BLUE, btn_menu)
            
            draw_text("再玩一次", self.font_style, config.BLACK, self.screen, btn_play_again.centerx, btn_play_again.centery)
            draw_text("主菜单", self.font_style, config.WHITE, self.screen, btn_menu.centerx, btn_menu.centery)
            
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    over = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if btn_play_again.collidepoint(pos):
                        self.state = "GAME"
                        self.reset_game()
                        over = False
                    elif btn_menu.collidepoint(pos):
                        self.state = "MENU"
                        over = False

    def settings_menu(self):
        settings_run = True
        
        while settings_run:
            self.screen.fill(config.GRAY)
            draw_text("设置 (Settings)", self.title_font, config.BLACK, self.screen, self.current_width/2, self.current_height/6)
            
            # --- Draw Difficulty (FPS) Selection ---
            left_arrow_diff = pygame.Rect(self.current_width/2 + 50, self.current_height/3, 50, 40)
            right_arrow_diff = pygame.Rect(self.current_width/2 + 250, self.current_height/3, 50, 40)
            
            draw_text("蛇速度 (FPS):", self.font_style, config.BLACK, self.screen, self.current_width/4, self.current_height/3 + 20)
            
            pygame.draw.rect(self.screen, config.WHITE, left_arrow_diff)
            pygame.draw.rect(self.screen, config.WHITE, right_arrow_diff)
            draw_text("-", self.font_style, config.BLACK, self.screen, left_arrow_diff.centerx, left_arrow_diff.centery)
            draw_text("+", self.font_style, config.BLACK, self.screen, right_arrow_diff.centerx, right_arrow_diff.centery)
            
            draw_text(str(self.snake_speed), self.font_style, config.RED, self.screen, self.current_width/2 + 150, self.current_height/3 + 20)
            
            # --- Draw Color Selection ---
            left_arrow_color = pygame.Rect(self.current_width/2 + 50, self.current_height/2, 50, 40)
            right_arrow_color = pygame.Rect(self.current_width/2 + 250, self.current_height/2, 50, 40)
            
            draw_text("蛇颜色 (Color):", self.font_style, config.BLACK, self.screen, self.current_width/4, self.current_height/2 + 20)
            
            pygame.draw.rect(self.screen, config.WHITE, left_arrow_color)
            pygame.draw.rect(self.screen, config.WHITE, right_arrow_color)
            draw_text("<", self.font_style, config.BLACK, self.screen, left_arrow_color.centerx, left_arrow_color.centery)
            draw_text(">", self.font_style, config.BLACK, self.screen, right_arrow_color.centerx, right_arrow_color.centery)

            current_color_name, current_color_val = self.colors[self.color_index]
            draw_text(current_color_name, self.font_style, current_color_val, self.screen, self.current_width/2 + 150, self.current_height/2 + 20)

            # --- Draw Resolution Selection ---
            left_arrow_res = pygame.Rect(self.current_width/2 + 50, self.current_height/1.5, 50, 40)
            right_arrow_res = pygame.Rect(self.current_width/2 + 250, self.current_height/1.5, 50, 40)

            draw_text("屏幕分辨率:", self.font_style, config.BLACK, self.screen, self.current_width/4, self.current_height/1.5 + 20)
            
            pygame.draw.rect(self.screen, config.WHITE, left_arrow_res)
            pygame.draw.rect(self.screen, config.WHITE, right_arrow_res)
            draw_text("<", self.font_style, config.BLACK, self.screen, left_arrow_res.centerx, left_arrow_res.centery)
            draw_text(">", self.font_style, config.BLACK, self.screen, right_arrow_res.centerx, right_arrow_res.centery)
            
            current_res = f"{self.resolutions[self.res_index][0]}x{self.resolutions[self.res_index][1]}"
            draw_text(current_res, self.font_style, config.BLACK, self.screen, self.current_width/2 + 150, self.current_height/1.5 + 20)

            # --- Back Button ---
            btn_back = pygame.Rect(self.current_width/2 - 100, self.current_height - 100, 200, 50)
            pygame.draw.rect(self.screen, config.BLACK, btn_back)
            draw_text("返回 (Back)", self.font_style, config.WHITE, self.screen, btn_back.centerx, btn_back.centery)
            
            pygame.display.update()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    settings_run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if btn_back.collidepoint(pos):
                        self.state = "MENU"
                        settings_run = False
                    
                    # Snake Speed (FPS) Interaction
                    elif left_arrow_diff.collidepoint(pos):
                        self.snake_speed = max(1, self.snake_speed - 1)
                    elif right_arrow_diff.collidepoint(pos):
                        self.snake_speed = min(60, self.snake_speed + 1)
                    
                    # Color Interaction
                    elif left_arrow_color.collidepoint(pos):
                        self.color_index = (self.color_index - 1) % len(self.colors)
                        self.snake_color_name, self.snake_color = self.colors[self.color_index]
                    elif right_arrow_color.collidepoint(pos):
                        self.color_index = (self.color_index + 1) % len(self.colors)
                        self.snake_color_name, self.snake_color = self.colors[self.color_index]

                    # Resolution Interaction
                    elif left_arrow_res.collidepoint(pos):
                        self.res_index = (self.res_index - 1) % len(self.resolutions)
                        self.current_width, self.current_height = self.resolutions[self.res_index]
                        self.screen = pygame.display.set_mode((self.current_width, self.current_height))
                    elif right_arrow_res.collidepoint(pos):
                        self.res_index = (self.res_index + 1) % len(self.resolutions)
                        self.current_width, self.current_height = self.resolutions[self.res_index]
                        self.screen = pygame.display.set_mode((self.current_width, self.current_height))

    def leaderboard_menu(self):
        leader_run = True
        while leader_run:
            self.screen.fill(config.BLACK)
            draw_text("排行榜", self.title_font, config.YELLOW, self.screen, self.current_width/2, self.current_height/4)
            
            high_score = load_high_score()
            draw_text(f"最高分: {high_score}", self.score_font, config.WHITE, self.screen, self.current_width/2, self.current_height/2)
            
            btn_back_l = pygame.Rect(self.current_width/2 - 100, self.current_height - 100, 200, 50)
            pygame.draw.rect(self.screen, config.BLUE, btn_back_l)
            draw_text("返回", self.font_style, config.WHITE, self.screen, btn_back_l.centerx, btn_back_l.centery)
            
            pygame.display.update()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    leader_run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn_back_l.collidepoint(event.pos):
                        self.state = "MENU"
                        leader_run = False
