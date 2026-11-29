from src import config
from src.button import Button
from src.cards import *

button_margin = 20
button_size = 48
button_y = config.HEIGHT - button_margin - button_size

shuffle_button = Button(button_margin, button_y, config.shuffle_icon, shuffle_cards)
left_button = Button(config.WIDTH // 2 - 95, button_y, config.left_icon, previous_card)
flip_button = Button(config.WIDTH // 2 - 24, button_y, config.flip_icon, flip_card)
right_button = Button(config.WIDTH // 2 + 47, button_y, config.right_icon, next_card)
