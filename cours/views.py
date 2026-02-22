from django.shortcuts import render, redirect, get_object_or_404

from cours.forms import CourseForm, VideoCourseForm
from cours.models import Course, PrincipalBranche, VideoCourse


def list_courses(request):
    courses = Course.objects.all().order_by('branche')
    courses_video = VideoCourse.objects.all().order_by('branche')
    branches = PrincipalBranche.objects.all().order_by('nom')

    context = {'courses': courses, 'branches': branches, 'courses_video': courses_video}
    return render(request, 'list_course.html', context=context)

def view_course(request, slug):
    course = get_object_or_404(Course, slug=slug)
    return render(request, 'view_course.html', {'course': course})

def view_video_course(request, slug):
    course_video = get_object_or_404(VideoCourse, slug=slug)
    return render(request, 'video_course.html', {'course_video': course_video})

def create_cours(request):
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            cours = form.save(commit=False)
            cours.titulaire = request.user
            cours.save()
            return redirect('list_course')
    else:
        form = CourseForm()
    return render(request, 'course.html', {'form': form})

def create_video_cours(request):
    if request.method == 'POST':
        form = VideoCourseForm(request.POST, request.FILES)
        if form.is_valid():
            cours = form.save(commit=False)
            cours.titulaire = request.user
            cours.save()
            return redirect('list_course')
    else:
        form = VideoCourseForm()

    return render(request, 'course.html', {'form': form})


def mes_cours(request):
    return render(request, 'my_courses.html')