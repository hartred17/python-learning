import pygame


class Rocket:
    """Класс для управления кораблем."""

    def __init__(self, r_game):
        """Инициализирует корабль и задает его начальную позицию."""
        self.screen = r_game.screen
        self.settings = r_game.settings
        self.screen_rect = r_game.screen.get_rect()

        # Загружает изображение корабля и получает прямоугольник.
        self.image = pygame.image.load("images/rocket.bmp")
        self.rect = self.image.get_rect()

        # Каждая новая ракета появляеся в центре экрана.
        self.rect.center = self.screen_rect.center

        # Сохранение вещественной координаты центра корабля.
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        # Флаги перемещения начинаем с неподвижного корабля.
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def update(self):
        """Обновляет позицию корабля с учетом флагов."""
        # Обновляет атрибут x, не rect.
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.rocket_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.rocket_speed

        # Обновляет атрибут y, не rect.
        if self.moving_up and self.rect.top > 0:
            self.y -= self.settings.rocket_speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.rocket_speed
        # Обновление атрибута rect на основании self.x и y.
        self.rect.x = self.x  # pyright: ignore[reportAttributeAccessIssue]
        self.rect.y = self.y  # pyright: ignore[reportAttributeAccessIssue]

    def blitme(self):
        """Рисует корабль в текущей позиции."""
        self.screen.blit(self.image, self.rect)
