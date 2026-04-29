from django.db import models

COURSE_CHOICES = [
    ('web_dev', 'Web Development'),
    ('data_science', 'Data Science'),
    ('ai_ml', 'AI / Machine Learning'),
    ('mobile_dev', 'Mobile Development'),
    ('cyber_security', 'Cyber Security'),
    ('cloud_computing', 'Cloud Computing'),
    ('other', 'Other'),
]

STATUS_CHOICES = [
    ('new', 'New'),
    ('contacted', 'Contacted'),
    ('enrolled', 'Enrolled'),
    ('dropped', 'Dropped'),
]

class Student(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    course_interest = models.CharField(max_length=50, choices=COURSE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.get_course_interest_display()}"

    class Meta:
        ordering = ['-created_at']
