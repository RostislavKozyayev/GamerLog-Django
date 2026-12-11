from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("games/", views.game_list, name="game_list"),
    path("games/<int:pk>/", views.game_detail, name="game_detail"),
    path("games/add/", views.game_add, name="game_add"),
    path("games/<int:pk>/edit/", views.game_edit, name="game_edit"),
    path("about/", views.about, name="about"),
]
