from django.db import models
from accounts.models import CustomUser , CustomUserProfile
from django.core.exceptions import ValidationError
from django.utils import timezone


# Create your models here.

DEGREE_CHOICES = [
    ('phd', 'PhD'),
    ('master', 'Master'),
    ('bachelor', 'Bachelor'),
]

SUBJECT_CHOICES = [
    ('computer_science', 'Computer Science'),
    ('information_technology', 'Information Technology'),
    ('software_engineering', 'Software Engineering'),
    ('networking', 'Networking'),
    ('artificial_intelligence', 'Artificial Intelligence'),
    ('data_science', 'Data Science'),
    ('cyber_security', 'Cyber Security'),
    ('machine_learning', 'Machine Learning'),
    ('cloud_computing', 'Cloud Computing'),
    ('web_development', 'Web Development'),
]




class Education(models.Model):
    profile = models.ForeignKey(CustomUserProfile , on_delete=models.CASCADE, related_name="educations")
    degree = models.CharField(max_length=50, choices=DEGREE_CHOICES , blank=True, null=True)
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES , blank=True, null=True)
    institution = models.CharField(max_length=250 , blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True) 


    def clean(self):
        if self.start_date and self.end_date and self.start_date > self.end_date:
            raise ValidationError("Start date cannot be after end date.")
        

    def __str__(self):
        return f"{self.get_degree_display()} in {self.get_subject_display()} at {self.institution}"







