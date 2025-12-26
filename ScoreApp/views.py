from django.shortcuts import render, redirect
from django.contrib import messages
from core.decorators import login_required_custom

@login_required_custom
def score_list(request):
    if 'scores' not in request.session:
        request.session['scores'] = [
            {'id': 1, 'student_name': 'John Doe', 'subject': 'Mathematics', 'score': 85},
            {'id': 2, 'student_name': 'Jane Smith', 'subject': 'Physics', 'score': 92},
        ]
        request.session.modified = True
    
    scores = request.session.get('scores', [])
    return render(request, 'scoreapp/list.html', {'scores': scores})

@login_required_custom
def score_add(request):
    if request.method == 'POST':
        scores = request.session.get('scores', [])
        
        new_id = max([s['id'] for s in scores], default=0) + 1
        
        new_score = {
            'id': new_id,
            'student_name': request.POST.get('student_name'),
            'subject': request.POST.get('subject'),
            'score': float(request.POST.get('score')),
        }
        
        scores.append(new_score)
        request.session['scores'] = scores
        request.session.modified = True
        
        messages.success(request, f'Score for {new_score["student_name"]} added successfully!')
        return redirect('score_list')
    
    return render(request, 'scoreapp/add.html')

@login_required_custom
def score_edit(request, score_id):
    scores = request.session.get('scores', [])
    score = next((s for s in scores if s['id'] == int(score_id)), None)
    
    if not score:
        messages.error(request, 'Score not found!')
        return redirect('score_list')
    
    if request.method == 'POST':
        score['student_name'] = request.POST.get('student_name')
        score['subject'] = request.POST.get('subject')
        score['score'] = float(request.POST.get('score'))
        
        request.session['scores'] = scores
        request.session.modified = True
        
        messages.success(request, 'Score updated successfully!')
        return redirect('score_list')
    
    return render(request, 'scoreapp/edit.html', {'score': score})

@login_required_custom
def score_delete(request, score_id):
    scores = request.session.get('scores', [])
    score = next((s for s in scores if s['id'] == int(score_id)), None)
    
    if score:
        student_name = score['student_name']
        scores = [s for s in scores if s['id'] != int(score_id)]
        request.session['scores'] = scores
        request.session.modified = True
        
        messages