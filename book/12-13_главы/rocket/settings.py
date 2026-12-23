class Settings:
    """Класс для хранения всех настроек игры "Rocket."""

    def __init__(self):
        """Инициализирует настройки игры."""
        # Параметры экрана.
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (0, 0, 0)

        # Настройки корабля.
        self.rocket_speed = 10
