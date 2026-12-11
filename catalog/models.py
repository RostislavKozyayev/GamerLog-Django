from django.db import models


class Developer(models.Model):
    """Студия-разработчик видеоигр."""

    name = models.CharField("Название студии", max_length=120, unique=True)
    country = models.CharField("Страна", max_length=80, blank=True)

    class Meta:
        verbose_name = "Разработчик"
        verbose_name_plural = "Разработчики"

    def __str__(self):
        return self.name


class Genre(models.Model):
    """Игровой жанр (RPG, Action и т.д.)."""

    name = models.CharField("Жанр", max_length=60, unique=True)

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"

    def __str__(self):
        return self.name


class Game(models.Model):
    """Карточка видеоигры в каталоге GamerLog."""

    title = models.CharField("Название игры", max_length=200)
    description = models.TextField("Описание", blank=True)
    platform = models.CharField("Платформы", max_length=100, default="PC, PS5, Xbox")
    metacritic_score = models.IntegerField("Рейтинг Metacritic", null=True, blank=True)
    release_year = models.IntegerField("Год выхода", default=2026)
    is_released = models.BooleanField("Уже вышла", default=True)
    image_url = models.CharField("Ссылка на обложку", blank=True)
    created_at = models.DateTimeField("Дата добавления", auto_now_add=True)

    # Связь "многие к одному" (у одной студии много игр)
    developer = models.ForeignKey(
        Developer,
        on_delete=models.CASCADE,
        related_name="games",
        verbose_name="Разработчик",
    )
    # Связь "многие ко многим" (у игры несколько жанров)
    genres = models.ManyToManyField(
        Genre, related_name="games", verbose_name="Жанры", blank=True
    )

    class Meta:
        verbose_name = "Игра"
        verbose_name_plural = "Игры"

    def __str__(self):
        return f"{self.title} ({self.release_year})"
