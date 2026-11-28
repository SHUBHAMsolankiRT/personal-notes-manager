from django.urls import path
from .views import *

urlpatterns = [
    path('', login_page, name='login_page'),
    path('login/', login_view, name='login'),
    path('log_out/', log_out, name='log_out'),
    path('signup/', sign_up, name='sign_up'),
    path('dashboard/', Dashboard, name='dashboard'),
    path('addNotes/', add_notes, name='addNotes'),
    path('addingNotes/', adding_notes, name='addingNotes'),
    path('edit_notes/<int:note_id>/<idt>', edit_notes, name='edit_notes'),
    path('update_note/<int:note_id>/<idt>', update_note, name='update_note'),
    path('delete_note/<int:note_id>/', delete_note, name='delete_note'),
    path('view_notes/<int:note_id>/', view_notes, name='view_notes'),
]
