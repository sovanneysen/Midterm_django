from django.shortcuts import render, redirect
from django.contrib import messages
from core.decorators import login_required_custom
import json

@login_required_custom
def student_list(request):
    # Initialize session data for students
    if 'students' not in request.session:
        request.session['students'] = [
            {'id': 1, 'name': 'John Doe', 'email': 'john@example.com', 'major': 'Computer Science'},
            {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com', 'major': 'Engineering'},
        ]
        request.session.modified = True
    
    students = request.session.get('students', [])
    return render(request, 'studentapp/list.html', {'students': students})

@login_required_custom
def student_add(request):
    if request.method == 'POST':
        students = request.session.get('students', [])
        
        # Generate ID
        new_id = max([s['id'] for s in students], default=0) + 1
        
        new_student = {
            'id': new_id,
            'name': request.POST.get('name'),
            'email': request.POST.get('email'),
            'major': request.POST.get('major'),
        }
        
        students.append(new_student)
        request.session['students'] = students
        request.session.modified = True
        
        messages.success(request, f'Student {new_student["name"]} added successfully!')
        return redirect('student_list')
    
    return render(request, 'studentapp/add.html')

@login_required_custom
def student_edit(request, student_id):
    students = request.session.get('students', [])
    student = next((s for s in students if s['id'] == int(student_id)), None)
    
    if not student:
        messages.error(request, 'Student not found!')
        return redirect('student_list')
    
    if request.method == 'POST':
        student['name'] = request.POST.get('name')
        student['email'] = request.POST.get('email')
        student['major'] = request.POST.get('major')
        
        request.session['students'] = students
        request.session.modified = True
        
        messages.success(request, f'Student {student["name"]} updated successfully!')
        return redirect('student_list')
    
    return render(request, 'studentapp/edit.html', {'student': student})

@login_required_custom
def student_delete(request, student_id):
    students = request.session.get('students', [])
    student = next((s for s in students if s['id'] == int(student_id)), None)
    
    if student:
        student_name = student['name']
        students = [s for s in students if s['id'] != int(student_id)]
        request.session['students'] = students
        request.session.modified = True
        
        messages.success(request, f'Student {student_name} deleted successfully!')
    else:
        messages.error(request, 'Student not found!')
    
    return redirect('student_list')