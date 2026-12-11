from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import GameForm
from .models import Game, Genre


def home(request):
    """Главная страница: топ-5 игр по рейтингу и общие счётчики."""
    top_games = (
        Game.objects.select_related("developer")
        .prefetch_related("genres")
        .filter(metacritic_score__isnull=False)
        .order_by("-metacritic_score")[:6]
    )
    total_games = Game.objects.count()
    return render(
        request,
        "catalog/home.html",
        {
            "top_games": top_games,
            "total_games": total_games,
        },
    )


def game_list(request):
    """Каталог игр с поиском по названию/студии и фильтрацией по жанру."""
    query = request.GET.get("q", "").strip()
    genre_id = request.GET.get("genre", "")
    selected_genre_int = int(genre_id) if genre_id.isdigit() else None

    games = (
        Game.objects.select_related("developer")
        .prefetch_related("genres")
        .order_by("-metacritic_score", "title")
    )
    genres = Genre.objects.all().order_by("name")

    if query:
        games = games.filter(
            Q(title__icontains=query) | Q(developer__name__icontains=query)
        )
    if selected_genre_int:
        games = games.filter(genres__id=selected_genre_int)

    return render(
        request,
        "catalog/game_list.html",
        {
            "games": games,
            "genres": genres,
            "query": query,
            "selected_genre": selected_genre_int,
        },
    )


def game_detail(request, pk):
    """Детальная страница одной игры."""
    game = get_object_or_404(Game, pk=pk)
    return render(request, "catalog/game_detail.html", {"game": game})


def game_add(request):
    """Добавление новой игры через ModelForm."""
    if request.method == "POST":
        form = GameForm(request.POST)
        if form.is_valid():
            game = form.save()
            messages.success(
                request, f"Игра «{game.title}» успешно добавлена в каталог!"
            )
            return redirect("game_detail", pk=game.pk)
    else:
        form = GameForm()

    return render(
        request,
        "catalog/game_form.html",
        {
            "form": form,
            "page_title": "Добавить игру",
        },
    )


def game_edit(request, pk):
    """Редактирование существующей игры."""
    game = get_object_or_404(Game, pk=pk)
    if request.method == "POST":
        form = GameForm(request.POST, instance=game)
        if form.is_valid():
            form.save()
            messages.success(request, f"Изменения для «{game.title}» сохранены!")
            return redirect("game_detail", pk=game.pk)
    else:
        form = GameForm(instance=game)

    return render(
        request,
        "catalog/game_form.html",
        {
            "form": form,
            "page_title": f"Редактировать: {game.title}",
        },
    )


def about(request):
    """Страница «О проекте»."""
    return render(request, "catalog/about.html")
