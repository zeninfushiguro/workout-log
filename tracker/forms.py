from django import forms
from .models import Exercise, Workout, WorkoutSet


class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ["title", "date", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }


class ExerciseForm(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = ["name", "muscle_group"]


class SetForm(forms.ModelForm):
    class Meta:
        model = WorkoutSet
        fields = ["exercise", "reps", "weight"]

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields["exercise"].queryset = Exercise.objects.filter(user=user)