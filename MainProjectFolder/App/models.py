from django.db import models
from django.contrib.auth.models import User
from datetime import datetime, date
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
#from ckeditor_uploader.fields import RichTextUploadingField
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.utils import timezone
from django.utils import timezone
from django.conf import settings
from django.db.models.signals import pre_save,post_save
from django.dispatch import receiver
from django.contrib.auth.models import AbstractBaseUser
import random
from datetime import timedelta
# Create your models here.





class MyUserManager(BaseUserManager):
    def create_user(self, email, username,first_name,last_name, phone, password=None):
        if not email:
            raise ValueError("email is required")
        if not username:
            raise ValueError("Your user name is required")

        


        
        

        user=self.model(
            email=self.normalize_email(email),
            username=username,
            phone=phone,
            first_name=first_name,
            last_name=last_name,
            #expo_push_token=expo_push_token,
            
            
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self, email, phone,first_name, last_name, username, password=None):
        user=self.create_user(
            email=self.normalize_email(email),
            username=username,
            password=password,
            phone=phone,
            first_name=first_name,
            last_name=last_name,
            #expo_push_token=None  # Superuser doesn't require expo_push_token
            

        )
        user.is_admin=True
        user.is_staff=True
        user.is_customer=False
        
        user.is_superuser=True
        user.save(using=self._db)
        return user

    

  
class MyUser(AbstractBaseUser):
    email=models.EmailField(verbose_name="email", max_length=100, unique=True)
    first_name=models.CharField(verbose_name="first name", max_length=100, unique=False)
    username=models.CharField(verbose_name="user name", max_length=100, unique=True)
    middle_name=models.CharField(verbose_name="middle name", max_length=100, unique=False)
    last_name=models.CharField(verbose_name="last name", max_length=100, unique=False)
    company_name=models.CharField(verbose_name="company name",blank=True,null=True, max_length=500, unique=False)
    phone=models.CharField(verbose_name="phone", max_length=10)
    Location=models.CharField(verbose_name="Mahali", max_length=200, blank=True, null=True)
    
    #phone=models.CharField(verbose_name="phone", max_length=15)
    profile_image = models.ImageField(upload_to='media/',verbose_name="Picha Ya Mtu", blank=True, null=True)
    #profile_image = models.ImageField(upload_to='media/',verbose_name="Picha Ya Mtu", blank=True, null=True, default='mtu.jpg')
    date_joined=models.DateTimeField(verbose_name="date joined", auto_now_add=True)
    # Role_Choices = (
    #         ('MULTI TEACHER', 'MULTI TEACHER'),
    #         ('PHYSICS TEACHER', 'PHYSICS TEACHER'),
    #         ('CHEMISTRY TEACHER', 'CHEMISTRY TEACHER'),
    #         ('BIOLOGY TEACHER', 'BIOLOGY TEACHER'),
    #         ('ENGLISH TEACHER', 'ENGLISH TEACHER'),
    #         ('CIVICS TEACHER', 'CIVICS TEACHER'),
    #         ('MATHEMATICS TEACHER', 'MATHEMATICS TEACHER'),
    #         ('HISTORY TEACHER', 'HISTORY TEACHER'),
    #         ('GEOGRAPHY TEACHER', 'GEOGRAPHY TEACHER'),
    #         ('KISWAHILI TEACHER', 'KISWAHILI TEACHER'),
    #     )

    # role=models.CharField(verbose_name="role", choices=Role_Choices, max_length=50)
    last_login=models.DateTimeField(verbose_name="last login", auto_now=True)
    is_admin=models.BooleanField(default=False)
    is_active=models.BooleanField(default=True)
    is_staff=models.BooleanField(default=True)
    is_superuser=models.BooleanField(default=False)
    is_customer=models.BooleanField(default=True)

    hide_email = models.BooleanField(default=True)

    # expo_push_token = models.CharField(max_length=255, blank=True, null=True)

    


    USERNAME_FIELD="username"
    REQUIRED_FIELDS=['email','phone']
    
    objects=MyUserManager()

    def __str__(self):
        return self.username


    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    # Method to update push token
    # def update_push_token(self, token):
    #     self.expo_push_token = token
    #     self.save()






class OTP(models.Model):
    user = models.ForeignKey(MyUser, on_delete=models.PROTECT)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.otp:
            self.otp = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        super().save(*args, **kwargs)

    def is_valid(self):
        from django.utils import timezone
        return self.created_at >= timezone.now() - timezone.timedelta(minutes=10)







class PostCategory(models.Model):
    
    Category = models.CharField(verbose_name="Category Name",max_length=100, blank=True,null=True)
    Created = models.DateTimeField(auto_now_add=True)
    Updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.Category}"
    
    class Meta:
        verbose_name_plural = "Post Category"






class AllPosts(models.Model):
    YouTubeLink = models.URLField(verbose_name="YouTube Video Link", max_length=5000, blank=True, null=True)
    PostTitle = models.CharField(verbose_name="Post Title", max_length=500, blank=True,null=True)
    PostDescription = models.TextField(verbose_name="Post Description", max_length=10000, blank=False,null=False)
    PostImage = models.ImageField(upload_to='media/',verbose_name="Post Image", blank=True, null=True)
    
    Category = models.ForeignKey(PostCategory, verbose_name="Post Category",on_delete=models.CASCADE, blank=True,null=True)
    PostLocation = models.CharField(verbose_name="Post Location",max_length=200, blank=True,null=True)
    PostedBy = models.CharField(verbose_name="Posted By",max_length=500, blank=True,null=True)
    
    
    # phone = models.CharField(verbose_name="Namba Yako ya Simu",max_length=13, blank=True,null=True)
    # username = models.CharField(verbose_name="Jina Lako Kamili",max_length=500, blank=True,null=True)
    # UserRole = models.CharField(verbose_name="Aina Ya Mtumiaji",max_length=500, blank=True,null=True)
    # email = models.EmailField(verbose_name="Email Yako",max_length=200, blank=True,null=True)
    
    

    Created = models.DateTimeField(auto_now_add=True)
    Updated = models.DateTimeField(auto_now=True)

    #expo_push_token = models.CharField(max_length=255, blank=True, null=True)
    
    
    def __str__(self):
        return f"{self.PostTitle} "
    
    class Meta:
        verbose_name_plural = "All Posts"







class Trip(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    short_description = models.CharField(max_length=300, blank=True)
    description = models.TextField()
    itinerary = models.TextField(blank=True)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField()
    featured_image = models.ImageField(upload_to='trips/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('trip_detail', kwargs={'slug': self.slug})

class TripImage(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='trips/images/')
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Image for {self.trip.title}"

BOOKING_STATUS = (
    ('Pending', 'Pending'),
    ('Confirmed', 'Confirmed'),
    ('Cancelled', 'Cancelled'),
)

class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='bookings')
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    preferred_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} - {self.trip.title}"

