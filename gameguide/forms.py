from django.forms import ModelForm
from .models import GameguidePost,Comment
from django import forms

from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["name", "text"]


class GameguidePostForm(ModelForm):
    class Meta:
        model = GameguidePost
        # fields = ['category','title','comment','image1','image2']
        fields = ['title','comment','image1','image2']

