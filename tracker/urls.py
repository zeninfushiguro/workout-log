from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("profile/", views.ProfileView.as_view(), name="profile"),
    path("workouts/new/", views.WorkoutCreateView.as_view(), name="workout_create"),
    path("workouts/<int:pk>/", views.WorkoutDetailView.as_view(), name="workout_detail"),
    path("workouts/<int:pk>/edit/", views.WorkoutUpdateView.as_view(), name="workout_update"),
    path("workouts/<int:pk>/delete/", views.WorkoutDeleteView.as_view(), name="workout_delete"),
    path("exercises/", views.ExerciseListView.as_view(), name="exercise_list"),
    path("exercises/new/", views.ExerciseCreateView.as_view(), name="exercise_create"),
    path("exercises/<int:pk>/edit/", views.ExerciseUpdateView.as_view(), name="exercise_update"),
    path("exercises/<int:pk>/delete/", views.ExerciseDeleteView.as_view(), name="exercise_delete"),
    path("workouts/<int:workout_pk>/sets/new/", views.SetCreateView.as_view(), name="set_create"),
    path("sets/<int:pk>/delete/", views.SetDeleteView.as_view(), name="set_delete"),
]