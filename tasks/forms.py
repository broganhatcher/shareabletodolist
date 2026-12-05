from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import TaskList, task


class TaskForm(forms.ModelForm):
    class Meta:
        model = task
        fields = ("text", "tag", "priority")
        widgets = {
            "text": forms.TextInput(attrs={"placeholder": "Task"}),
            "tag": forms.TextInput(attrs={"placeholder": "field or focus"}),
        }
class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = get_user_model()
        fields = ("username", "display_name", "bio", "email")


class ShareTaskForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={"placeholder": "Username to share with"}),
    )


class TaskListForm(forms.ModelForm):
    class Meta:
        model = TaskList
        fields = ("name",)


class ShareListForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={"placeholder": "Username to add"}),
    )
