from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import AddNotes


# ---------- Authentication ----------
def login_page(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'login.html')


def login_view(request):
    if request.method != 'POST':
        return redirect('login_page')
    username = request.POST.get('username', '').strip()
    password = request.POST.get('password', '')
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return redirect('dashboard')
    if User.objects.filter(username=username).exists():
        messages.error(request, 'Enter valid password!')
    else:
        messages.error(request, 'Account does not exist!')
    return render(request, 'login.html', {'show_login': True})


def sign_up(request):
    if request.method != 'POST':
        return render(request, 'login.html', {'show_signup': True})
    username = request.POST.get('username', '').strip()
    password = request.POST.get('password', '')
    con_password = request.POST.get('con-password', '')
    ctx = {'show_signup': True}
    if not username or not password:
        messages.error(request, 'Username and password are required!')
    elif password != con_password:
        messages.error(request, 'Enter same password!')
    elif len(password) < 6:
        messages.error(request, 'Password must be at least 6 characters!')
    elif User.objects.filter(username=username).exists():
        messages.error(request, 'Username already taken!')
    else:
        User.objects.create_user(username=username, password=password)
        messages.success(request, 'Account created successfully! Please log in.')
        return redirect('login_page')
    return render(request, 'login.html', ctx)


def log_out(request):
    logout(request)
    return redirect('login_page')


# ---------- Notes ----------
@login_required
def Dashboard(request):
    search = request.GET.get('search', '').strip()
    category = request.GET.get('category', '')
    all_notes = AddNotes.objects.filter(user=request.user)
    notes = all_notes
    if search:
        notes = notes.filter(
            Q(title__icontains=search) | Q(content__icontains=search) | Q(category__icontains=search)
        )
    if category:
        notes = notes.filter(category=category)
    categories = [
        {'name': name, 'count': all_notes.filter(category=name).count()}
        for name, _ in AddNotes.CATEGORY_CHOICES
    ]
    return render(request, 'Dashboard.html', {
        'notes': notes,
        'selected_category': category,
        'search': search,
        'categories': categories,
        'total': all_notes.count(),
    })


@login_required
def add_notes(request):
    return render(request, 'AddNotes.html', {'categories': AddNotes.CATEGORY_CHOICES})


@login_required
@require_POST
def adding_notes(request):
    title = request.POST.get('title', '').strip()
    category = request.POST.get('category', 'Personal')
    content = request.POST.get('content', '')
    if not title:
        messages.error(request, 'Title is required!')
        return redirect('addNotes')
    if category not in dict(AddNotes.CATEGORY_CHOICES):
        category = 'Personal'
    AddNotes.objects.create(user=request.user, title=title[:60], category=category, content=content)
    messages.success(request, 'Note added successfully!')
    return redirect('dashboard')


@login_required
def edit_notes(request, note_id, idt):
    note = get_object_or_404(AddNotes, id=note_id, user=request.user)
    return render(request, 'EditNotes.html', {
        'note': note, 'idt': idt, 'categories': AddNotes.CATEGORY_CHOICES})


@login_required
@require_POST
def update_note(request, note_id, idt):
    note = get_object_or_404(AddNotes, id=note_id, user=request.user)
    title = request.POST.get('title', '').strip()
    category = request.POST.get('category', note.category)
    if not title:
        messages.error(request, 'Title is required!')
        return redirect('edit_notes', note_id, idt)
    if category not in dict(AddNotes.CATEGORY_CHOICES):
        category = note.category
    note.title, note.category = title[:60], category
    note.content = request.POST.get('content', '')
    note.save()
    messages.success(request, 'Note updated successfully!')
    return redirect('edit_notes', note_id, idt)


@login_required
@require_POST
def delete_note(request, note_id):
    note = get_object_or_404(AddNotes, id=note_id, user=request.user)
    note.delete()
    messages.success(request, 'Note deleted.')
    return redirect('dashboard')


@login_required
def view_notes(request, note_id):
    note = get_object_or_404(AddNotes, id=note_id, user=request.user)
    return render(request, 'ViewNote.html', {'note': note})
