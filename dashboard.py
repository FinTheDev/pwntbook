import pygame
from datetime import datetime
from src import config

title_font = pygame.font.Font("assets/fonts/LexendDeca-Medium.ttf", 23)
subtitle_font = pygame.font.Font("assets/fonts/LexendDeca-Regular.ttf", 13)
deck_font = pygame.font.Font("assets/fonts/LexendDeca-Medium.ttf", 18)
small_font = pygame.font.Font("assets/fonts/LexendDeca-Regular.ttf", 12)
plus_font = pygame.font.Font("assets/fonts/LexendDeca-Regular.ttf", 27)

margin = 20
content_width = config.WIDTH - margin * 2

deck_width = (content_width - 16) // 2
deck_height = 125

logo_y = 15
greeting_y = 58
subtitle_y = 90

search_rect = pygame.Rect(
    margin,
    125,
    content_width,
    36
)

section_y = search_rect.bottom + 19
deck_y = config.HEIGHT - deck_height - margin

deck_rect = pygame.Rect(
    margin,
    deck_y,
    deck_width,
    deck_height
)

create_rect = pygame.Rect(
    deck_rect.right + 16,
    deck_y,
    deck_width,
    deck_height
)

def get_time_of_day():
    current_hour = datetime.now().hour

    if 5 <= current_hour < 12:
        return "morning"
    elif 12 <= current_hour < 17:
        return "afternoon"
    else:
        return "evening"

def render_text(text, font, color):
    return font.render(text, True, color)

logo_surface = pygame.transform.smoothscale(config.logo, (38, 38))
wordmark_surface = render_text("pwntbook", deck_font, config.TEXT)

greeting_surface = render_text(
    f"good {get_time_of_day()}",
    title_font,
    config.ACCENT
)

subtitle_surface = render_text(
    "the study arc begins.",
    subtitle_font,
    config.TEXT_SECONDARY
)

section_surface = render_text(
    "YOUR DECKS",
    small_font,
    config.TEXT_SECONDARY
)

create_surface = render_text(
    "create deck",
    small_font,
    config.TEXT_SECONDARY
)

plus_surface = render_text("+", plus_font, config.ACCENT)

search_placeholder = render_text(
    "search decks...",
    small_font,
    config.TEXT_SECONDARY
)

def draw_dashboard(surface):
    surface.fill(config.BACKGROUND)
    
    surface.blit(logo_surface, (margin - 5, logo_y))
    surface.blit(wordmark_surface, (margin + 40, logo_y + 7))
    surface.blit(greeting_surface, (margin, greeting_y))
    surface.blit(subtitle_surface, (margin, subtitle_y))

    pygame.draw.rect(
        surface,
        config.SURFACE,
        search_rect,
        border_radius=10
    )

    surface.blit(
        config.search_icon,
        (search_rect.x + 13, search_rect.centery - 8)
    )

    surface.blit(
        search_placeholder,
        (search_rect.x + 42, search_rect.centery - 7)
    )

    surface.blit(section_surface, (margin, section_y))

    deck_count_surface = render_text(
        "1 deck",
        small_font,
        config.TEXT_SECONDARY
    )

    deck_count_rect = deck_count_surface.get_rect(
        midright=(config.WIDTH - margin, section_y + 6)
    )

    surface.blit(deck_count_surface, deck_count_rect)

    pygame.draw.rect(
        surface,
        config.SURFACE,
        deck_rect,
        border_radius=12
    )

    surface.blit(
        render_text("my cards", deck_font, config.TEXT),
        (deck_rect.x + 20, deck_rect.y + 17)
    )

    icon_y = deck_rect.bottom - 30

    surface.blit(
        config.stack_icon,
        (deck_rect.x + 20, icon_y)
    )

    card_count_surface = render_text(
        f"{len(config.cards)} cards",
        small_font,
        config.TEXT_SECONDARY
    )

    surface.blit(
        card_count_surface,
        (deck_rect.x + 40, icon_y)
    )

    pygame.draw.rect(
        surface,
        config.SURFACE,
        create_rect,
        border_radius=12
    )

    plus_rect = plus_surface.get_rect(
        center=(create_rect.centerx, create_rect.centery - 10)
    )

    surface.blit(plus_surface, plus_rect)

    create_text_rect = create_surface.get_rect(
        center=(create_rect.centerx, create_rect.centery + 25)
    )

    surface.blit(create_surface, create_text_rect)

def handle_click(pos):
    if deck_rect.collidepoint(pos):
        from src.cards import update_card
        update_card()
        config.current_screen = "flashcards"
