from django.db import models
from django.contrib.auth.models import AbstractBaseUser , BaseUserManager
from skill.models import Skill
from django.core.exceptions import ValidationError
from django.utils import timezone


# Create your models here.

class CustomUserManager(BaseUserManager):
    
    def create_user(self , first_name , last_name , username , email , password=None):

        if not email:
            raise ValueError('User must have an email address')
        
        if not username:
            raise ValueError('User must have an username')
        
        
        user = self.model(
            email = self.normalize_email(email),
            username = username,
            first_name = first_name , 
            last_name = last_name,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    
    def create_superuser(self , first_name , last_name , username , email , password=None):
        
        user = self.create_user(
            email = self.normalize_email(email),
            username = username,
            password=password,
            first_name = first_name , 
            last_name = last_name,
        )
        user.is_admin = True
        user.is_active = True
        user.is_staff = True
        user.is_superadmin = True
        user.is_job_seeker = False
        user.save(using=self._db)
        return user
    



class CustomUser(AbstractBaseUser):  
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    username = models.CharField(max_length=100 , unique=True)
    email = models.EmailField(max_length=100 , unique=True)
    phone_number = models.CharField(max_length=50 , blank=True)

    #required fields
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(auto_now_add=True)
    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now=True)
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)
    is_job_seeker = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username' , 'first_name' , 'last_name']

    objects = CustomUserManager()
    


    def __str__(self):
        return self.email
    


    def has_perm(self , perm , obj=None):
        return self.is_admin
    

    def has_module_perms(self , app_label):
        return True
    


EXPERIENCE_CHOICES = [(i, f"{i} years") for i in range(0, 31)]  

class CustomUserProfile(models.Model):
    customuser = models.OneToOneField(CustomUser , on_delete=models.CASCADE)
    skills = models.ManyToManyField(Skill , blank=True)
    min_experience = models.PositiveIntegerField(choices=EXPERIENCE_CHOICES, default=0 , blank=True)
    max_experience = models.PositiveIntegerField(choices=EXPERIENCE_CHOICES, default=0 , blank=True)
    created_at = models.DateTimeField(auto_now_add=True )
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.max_experience < self.min_experience:
            raise ValidationError("Max experience cannot be less than min experience.")
        

    def __str__(self):
        return f"{self.customuser.username} Profile"












