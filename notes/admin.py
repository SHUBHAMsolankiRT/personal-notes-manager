from django.contrib import admin
from .models import AddNotes


@admin.register(AddNotes)
class AddNotesAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'category', 'updated_at')
    list_filter = ('category',)
    search_fields = ('title', 'content')
