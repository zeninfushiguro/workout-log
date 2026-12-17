from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ExerciseForm, SetForm, WorkoutForm
from .models import Exercise, Workout, WorkoutSet


class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")


class OwnWorkoutsMixin(LoginRequiredMixin):
    model = Workout

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)


class ProfileView(OwnWorkoutsMixin, ListView):
    template_name = "tracker/profile.html"
    context_object_name = "workouts"

    def get_queryset(self):
        return super().get_queryset().order_by("-date", "-id")


class WorkoutCreateView(LoginRequiredMixin, CreateView):
    model = Workout
    form_class = WorkoutForm
    success_url = reverse_lazy("profile")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class WorkoutDetailView(OwnWorkoutsMixin, DetailView):
    pass


class WorkoutUpdateView(OwnWorkoutsMixin, UpdateView):
    form_class = WorkoutForm
    success_url = reverse_lazy("profile")


class WorkoutDeleteView(OwnWorkoutsMixin, DeleteView):
    success_url = reverse_lazy("profile")


class OwnExercisesMixin(LoginRequiredMixin):
    def get_queryset(self):
        return Exercise.objects.filter(user=self.request.user)

class ExerciseListView(OwnExercisesMixin, ListView):
    template_name = "tracker/exercise_list.html"
    context_object_name = "exercises"


class ExerciseCreateView(LoginRequiredMixin, CreateView):
    form_class = ExerciseForm
    template_name = "tracker/generic_form.html"
    success_url = reverse_lazy("exercise_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ExerciseUpdateView(OwnExercisesMixin, UpdateView):
    form_class = ExerciseForm
    template_name = "tracker/generic_form.html"
    success_url = reverse_lazy("exercise_list")


class ExerciseDeleteView(OwnExercisesMixin, DeleteView):
    template_name = "tracker/generic_confirm_delete.html"
    success_url = reverse_lazy("exercise_list")


class SetCreateView(LoginRequiredMixin, CreateView):
    form_class = SetForm
    template_name = "tracker/generic_form.html"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        self.workout = get_object_or_404(
            Workout, pk=self.kwargs["workout_pk"], user=self.request.user
        )
        return kwargs

    def form_valid(self, form):
        form.instance.workout = self.workout
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("workout_detail", args=[self.workout.pk])


class SetDeleteView(LoginRequiredMixin, DeleteView):
    template_name = "tracker/generic_confirm_delete.html"

    def get_queryset(self):
        return WorkoutSet.objects.filter(workout__user=self.request.user)

    def get_success_url(self):
        return reverse("workout_detail", args=[self.object.workout_id])