from django.contrib import admin
from App.models import *
# Register your models here.
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from import_export.admin import ImportExportModelAdmin

@admin.register(MyUser)
class MyUserAdmin(ImportExportModelAdmin):
    list_display=('first_name','last_name', 'username', 'email', 'phone', 'date_joined', 'last_login', 'is_admin', 'is_active')
    search_fields=('first_name','last_name', 'username')
    readonly_fields=('date_joined', 'last_login')
    filter_horizontal=()
    list_filter=('date_joined',)
    fieldsets=()

    add_fieldsets=(
        (None,{
            'classes':('wide'),
            'fields':('email', 'username','first_name','last_name', 'company_name', 'phone', 'password1', 'password2'),
        }),
    )

    ordering=('first_name',)



@admin.register(PostCategory)
class PostCategoryAdmin(ImportExportModelAdmin):
    list_display = [
        "id",
        "Category",
        
        "Created", 
        
    ]
    list_filter =["Category", "Created"]
    search_fields = ["Category"]



@admin.register(AllPosts)
class AllPostsAdmin(ImportExportModelAdmin):
    list_display = [
        "id",
        "PostTitle",
        "Category",
        "PostLocation",
        "PostedBy",
        "Created", 
        
    ]
    list_filter =["Category", "Created"]
    search_fields = ["PostTitle"]













class TripImageInline(admin.TabularInline):
    model = TripImage
    extra = 1

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date', 'end_date', 'cost', 'published')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [TripImageInline]

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'trip', 'status', 'created_at', 'email', 'phone')
    list_filter = ('status', 'created_at')
    search_fields = ('full_name', 'email', 'phone', 'trip__title')