from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='games_home'),
    path('number-guess/', views.number_guess, name='number_guess'),
    path('trivia/', views.trivia_quiz, name='trivia'),
    path('dice/', views.dice_game, name='dice'),
]
