from pygame import * 

class GameSprite(sprite.Sprite):

    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (55, 55))
        self.speed = player_speed
        
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


win_width = 700
win_height = 500 
window = display.set_mode((win_width , win_height))
display.set_caption("Maze game")
background = transform.scale(image.load("background.jpg"), (win_width, win_height)) 

game = True 
finish = False 
clock = time.Clock()
FPS = 60 

mixer.init() 
mixer.music.load('jungles.ogg')
mixer.music.play()
money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')




while game : 
    for e in event.get() : 
        if e.type == QUIT : 
            game = False 
    if not finish : 
        window.blit(background , (0,0))
    display.update()
    clock.tick(FPS)
