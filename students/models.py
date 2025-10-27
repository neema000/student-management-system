from django.db import models   # Django model system (maps Python classes to database tables)

# Each model = one database table
class Student(models.Model):
    name = models.CharField(max_length=100)        # A string field for student name
    email = models.EmailField(unique=True)         # Email must be unique (no duplicates)
    department = models.CharField(max_length=50)   # Stores department name like 'CS', 'EE', etc.
    roll_number = models.CharField(max_length=20, unique=True)  # Unique roll number for each student
    date_of_birth = models.DateField(null=True, blank=True)     # Optional DOB field
    date_created = models.DateTimeField(auto_now_add=True)      # Automatically stores creation time

    def __str__(self):
        # When printed, shows student name and roll number nicely
        return f"{self.name} ({self.roll_number})"
