from django.contrib import admin
from .models import Student  # Import the Student model we just created

# Register model so it appears in Django Admin
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    # These columns will show in admin panel list
    list_display = ('name', 'roll_number', 'department', 'email', 'date_created')
    
    # Enable search bar to find by name, roll number, or email
    search_fields = ('name', 'roll_number', 'email')
