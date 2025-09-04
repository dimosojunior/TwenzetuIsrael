from django import forms
from django.contrib.auth.models import User
from django import forms
from App.models import *


from django.forms import ModelForm
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm,PasswordChangeForm, UserChangeForm
from django.contrib.auth import authenticate

from django.conf import settings






class UserRegistrationForm(UserCreationForm):
	username = forms.IntegerField(
		required=True,
		#label=True,
		widget=forms.NumberInput(attrs={'class' :'input'})

	)
	email = forms.EmailField(
		required=True,
		widget=forms.EmailInput(attrs={'class': 'input'})
	)

	password1 = forms.CharField(
		required=True,
		#label=True,
		widget=forms.PasswordInput(attrs={'class' :'input'})

	)

	password2 = forms.CharField(
		required=True,
		#label=True,
		widget=forms.PasswordInput(attrs={'class' :'input'})

	)

	# Course = forms.ModelChoiceField(
	# 	queryset=Courses.objects.all(),
	# 	required=True,
	# 	label=False,
	# 	widget=forms.Select(attrs={'class': 'input'})
	# )

	# Year = forms.ModelChoiceField(
	# 	queryset=Years.objects.all(),
	# 	required=True,
	# 	widget=forms.Select(attrs={'class': 'input'})
	# )
    
    
    
	class Meta:
	    model = MyUser
	    fields = (
	    "email",
	    "username",
	    "password1",
	    "password2"
	    
	    

	    
         )
	def clean_email(self):
	    email = self.cleaned_data['email'].lower()
	    try:
	        myuser = MyUser.objects.get(email=email)
	    except Exception as e:
	        return email
	    raise forms.ValidationError(f"Email {email} is already exist.")

	def clean_username(self):
	    username = self.cleaned_data['username']
	    try:
	        myuser = MyUser.objects.get(username=username)
	    except Exception as e:
	        return username
	    raise forms.ValidationError(f"username {username} is already exist.")






class MyUserForm(UserCreationForm):
    
    
    
    class Meta:
        model = MyUser
        fields = (
        "email",
        "username",
        "password1",
        "password2",
        "phone",
        
        "profile_image",
        #"UserCodes",
        #"is_admin",
        "is_superuser",
        "is_staff",
        "is_active",
        
        "company_name"

        
         )
    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        try:
            myuser = MyUser.objects.get(email=email)
        except Exception as e:
            return email
        raise forms.ValidationError(f"Email {email} tayari ipo")

    def clean_username(self):
        username = self.cleaned_data['username']
        try:
            myuser = MyUser.objects.get(username=username)
        except Exception as e:
            return username
        raise forms.ValidationError(f"Jina {username} tayari lipo.")






class UpdateMyUserForm(forms.ModelForm): 
    class Meta:
        model = MyUser
        fields = (
    	"email",
        "username",
        # "password1",
        # "password2",
        "phone",
        
        "profile_image",
        #"UserCodes",
        #"is_admin",
        "is_superuser",
        "is_staff",
        "is_active",
        
        "company_name"
        

        
         )



class PostCategoryCreateForm(forms.ModelForm):
	

	class Meta:
		model = PostCategory
		fields = '__all__'



class AllPostsCreateForm(forms.ModelForm):
	

	class Meta:
		model = AllPosts
		fields = '__all__'













class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['full_name', 'email', 'phone', 'preferred_date', 'notes']
        widgets = {
            'preferred_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows':3}),
        }
