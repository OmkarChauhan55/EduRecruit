from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student, COURSE_CHOICES
from .forms import StudentForm

def student_list(request):
    students = Student.objects.all()
    course_filter = request.GET.get('course_interest', '')
    search_query = request.GET.get('q', '')

    if course_filter:
        students = students.filter(course_interest=course_filter)
    if search_query:
        students = students.filter(name__icontains=search_query) | students.filter(email__icontains=search_query)

    context = {
        'students': students,
        'course_choices': COURSE_CHOICES,
        'selected_course': course_filter,
        'search_query': search_query,
        'total': Student.objects.count(),
        'enrolled': Student.objects.filter(status='enrolled').count(),
        'new_leads': Student.objects.filter(status='new').count(),
    }
    return render(request, 'students/student_list.html', context)

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Student added successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/add_student.html', {'form': form})

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, '🗑️ Student removed.')
        return redirect('student_list')
    return render(request, 'students/confirm_delete.html', {'student': student})
