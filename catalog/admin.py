from django.contrib import admin

from .models import Developer, Game, Genre


@admin.register(Developer)
class DeveloperAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "country")
    search_fields = ("name", "country")
    ordering = ("name",)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "developer",
        "release_year",
        "metacritic_score",
        "is_released",
    )
    list_filter = ("is_released", "release_year", "genres", "developer")
    search_fields = ("title", "description", "developer__name")
    list_editable = ("metacritic_score", "is_released")
    ordering = ("-metacritic_score", "title")
