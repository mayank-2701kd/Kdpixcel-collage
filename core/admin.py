from django.contrib import admin
from .models import (
    Department, Course, Faculty, AdmissionInquiry, Profile, College, CollegeGallery,
    Event, Testimonial, Recruiter, NewsletterSubscription, ContactMessage,
    StudentAppliedCourse, StudentWishlist, Notification
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'head')
    search_fields = ('name', 'head')
    prepopulated_fields = {'name': ('name',)}


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'department', 'degree_type', 'duration', 'total_seats', 'admission_status', 'rating')
    list_filter = ('department', 'degree_type', 'admission_status', 'featured', 'popular')
    search_fields = ('title', 'course_code', 'degree_type')
    list_editable = ('rating', 'admission_status')


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ('name', 'naac_grade', 'nirf_rank', 'placement_percentage', 'rating', 'featured')
    list_filter = ('featured', 'popular', 'departments')
    search_fields = ('name', 'location', 'nirf_rank')
    filter_horizontal = ('departments', 'courses')
    list_editable = ('featured', 'rating')


@admin.register(CollegeGallery)
class CollegeGalleryAdmin(admin.ModelAdmin):
    list_display = ('college', 'caption')
    search_fields = ('college__name', 'caption')


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'department', 'title')
    list_filter = ('department',)
    search_fields = ('first_name', 'last_name', 'title')


@admin.register(AdmissionInquiry)
class AdmissionInquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'desired_course', 'submitted_at')
    search_fields = ('full_name', 'email', 'desired_course')
    readonly_fields = ('submitted_at',)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone', 'department', 'course')
    list_filter = ('role', 'department')
    search_fields = ('user__username', 'user__email')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'time', 'location', 'is_upcoming')
    list_filter = ('is_upcoming', 'date')
    search_fields = ('title', 'location')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'course_name', 'rating', 'is_featured')
    list_filter = ('is_featured', 'rating')
    search_fields = ('student_name',)


@admin.register(Recruiter)
class RecruiterAdmin(admin.ModelAdmin):
    list_display = ('name', 'website', 'is_active')
    search_fields = ('name',)


@admin.register(NewsletterSubscription)
class NewsletterSubscriptionAdmin(admin.ModelAdmin):
    list_display = ('email', 'subscribed_at', 'is_active')
    search_fields = ('email',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject')
    readonly_fields = ('created_at',)


@admin.register(StudentAppliedCourse)
class StudentAppliedCourseAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'applied_at', 'status')
    list_filter = ('status',)
    search_fields = ('student__username', 'course__title')


@admin.register(StudentWishlist)
class StudentWishlistAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'added_at')
    search_fields = ('student__username', 'course__title')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'is_read', 'created_at')
    list_filter = ('is_read',)
    search_fields = ('user__username', 'title')
