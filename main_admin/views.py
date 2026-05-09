from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import *



def main_index(request):
    courses = Course.objects.all()  # fetch all courses
    return render(request, 'main_home.html',{'courses':courses})


def about_page(request):
    return render(request, 'about_page.html')


def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username, password)

        user = authenticate(request, username=username, password=password)
        print(user)

        if user is not None:
            print("Its done")
            login(request, user)
            return redirect('admin_dashboard')  # change to your dashboard url name
        else:
            messages.error(request, "Invalid username or password")
            return redirect('admin_login')

    return render(request, 'admin_login.html')



def admin_logout(request):
    logout(request)  # ends the user session
    return redirect('main_index')  # redirect to login page



@login_required(login_url='admin_login')
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


#------------------------------------COURSE-------------------------------------#
#--------------------------------------------------------------------------------#


def view_courses(request):
    courses = Course.objects.all()  # fetch all courses
    return render(request, 'view_courses.html', {'courses': courses})



# --- Add Course ---
def add_course(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        rating = request.POST.get('rating') or 0.0
        image = request.FILES.get('image')

        Course.objects.create(
            title=title,
            description=description,
            rating=rating,
            image=image
        )
        messages.success(request, 'Course added successfully!')
        return redirect('view_courses')

    return render(request, 'add_course.html')


# --- Edit Course ---
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        course.title = request.POST.get('title')
        course.description = request.POST.get('description')
        course.rating = request.POST.get('rating') or 0.0

        if request.FILES.get('image'):
            course.image = request.FILES.get('image')

        course.save()
        messages.success(request, 'Course updated successfully!')
        return redirect('view_courses')

    return render(request, 'edit_course.html', {'course': course})


# --- Delete Course ---
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    messages.success(request, 'Course deleted successfully!')
    return redirect('view_courses')

