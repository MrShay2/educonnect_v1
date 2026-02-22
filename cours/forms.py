from django import forms

from cours.models import Course, VideoCourse


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        exclude = ['slug']


class VideoCourseForm(forms.ModelForm):
    class Meta:
        model = VideoCourse
        exclude = ['slug']