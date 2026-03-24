from pygame import *

'''Các lớp yêu cầu'''

# Lớp cha cho các sprite
class GameSprite(sprite.Sprite):
    # Hàm khởi tạo lớp
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        # Mỗi sprite phải lưu trữ một thuộc tính hình ảnh
        self.image = transform.scale(image.load(player_image), (55, 55))
        self.speed = player_speed
        # Mỗi sprite phải lưu trữ thuộc tính rect (khung hình chữ nhật)
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

# Lớp con cho sprite người chơi (điều khiển bằng mũi tên)
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

# Lớp con cho sprite kẻ thù (tự di chuyển)
class Enemy(GameSprite):
    side = "left" # Hướng di chuyển mặc định
    def update(self):
        if self.rect.x <= 470:
            self.side = "right"
        if self.rect.x >= win_width - 85:
            self.side = "left"

        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

# Lớp cho các sprite chướng ngại vật (tường)
class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.width = wall_width
        self.height = wall_height
        # Hình ảnh của tường — một hình chữ nhật có kích thước và màu sắc mong muốn
        self.image = Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        # Mỗi sprite phải lưu trữ thuộc tính rect
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

# Cảnh trò chơi:
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load("background.jpg"), (win_width, win_height))

# Nhân vật trò chơi:
player = Player('hero.png', 5, win_height - 80, 4)
monster = Enemy('cyborg.png', win_width - 80, 280, 2)
final = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)

# Các bức tường
w1 = Wall(154, 205, 50, 100, 20, 450, 10)
w2 = Wall(154, 205, 50, 100, 100, 480, 10)
w3 = Wall(154, 205, 50, 100, 20, 10, 380)

game = True
finish = False
clock = time.Clock()
FPS = 60

# Phông chữ và văn bản
font.init()
f = font.Font(None, 70)
win = f.render('YOU WIN!', True, (255, 215, 0))
lose = f.render('YOU LOSE!', True, (180, 0, 0))

# Nhạc nền và âm thanh
mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()
money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

# Vòng lặp trò chơi
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        window.blit(background, (0, 0))
        
        # Cập nhật vị trí
        player.update()
        monster.update()
        
       
        player.reset()
        monster.reset()
        final.reset()
        
        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()

        # Tình huống "Thua" (Va chạm kẻ thù hoặc tường)
        if sprite.collide_rect(player, monster) or sprite.collide_rect(player, w1) or \
           sprite.collide_rect(player, w2) or sprite.collide_rect(player, w3):
            finish = True
            window.blit(lose, (200, 200))
            kick.play()

        # Tình huống "Thắng" (Chạm vào kho báu)
        if sprite.collide_rect(player, final):
            finish = True
            window.blit(win, (200, 200))
            money.play()

    display.update()
    clock.tick(FPS)