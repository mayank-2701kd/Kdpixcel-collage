from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from .models import (
    AdmissionInquiry, Course, Department, Faculty, Profile, College, CollegeGallery,
    Event, Testimonial, Recruiter, NewsletterSubscription, ContactMessage
)


class AdmissionForm(forms.ModelForm):
    class Meta:
        model = AdmissionInquiry
        fields = ['full_name', 'email', 'phone', 'desired_course', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Full name', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email address', 'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone number', 'class': 'form-input'}),
            'desired_course': forms.TextInput(attrs={'placeholder': 'Desired course', 'class': 'form-input'}),
            'message': forms.Textarea(attrs={'placeholder': 'How can we help?', 'rows': 5, 'class': 'form-input'}),
        }


class StudentRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'form-input'}))
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'First name', 'class': 'form-input'}))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Last name', 'class': 'form-input'}))
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Phone', 'class': 'form-input'}))
    course = forms.ModelChoiceField(queryset=Course.objects.all(), required=False, widget=forms.Select(attrs={'class': 'form-input'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']


class FacultyRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'form-input'}))
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'First name', 'class': 'form-input'}))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Last name', 'class': 'form-input'}))
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Phone', 'class': 'form-input'}))
    department = forms.ModelChoiceField(queryset=Department.objects.all(), required=False, widget=forms.Select(attrs={'class': 'form-input'}))
    bio = forms.CharField(required=False, widget=forms.Textarea(attrs={'placeholder': 'Short bio', 'rows': 4, 'class': 'form-input'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Username', 'class': 'form-input'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'class': 'form-input'}))


class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-input'}))
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input'}))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']


class ProfileUpdateForm(forms.ModelForm):
    phone = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-input'}))
    course = forms.ModelChoiceField(queryset=Course.objects.all(), required=False, widget=forms.Select(attrs={'class': 'form-input'}))
    department = forms.ModelChoiceField(queryset=Department.objects.all(), required=False, widget=forms.Select(attrs={'class': 'form-input'}))
    bio = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-input', 'rows': 4}))

    class Meta:
        model = Profile
        fields = ['phone', 'course', 'department', 'bio', 'photo']


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = [
            'title', 'slug', 'department', 'degree_type', 'course_code', 'duration',
            'total_seats', 'eligibility', 'annual_fees', 'admission_status', 'rating',
            'reviews_count', 'short_description', 'key_subjects', 'career_opportunities',
            'placement_percentage', 'highest_package', 'average_package', 'internship_available',
            'image', 'brochure', 'syllabus', 'overview', 'about_course', 'semester_wise_syllabus',
            'curriculum', 'faculty_members', 'labs', 'projects', 'certifications',
            'placement_details', 'recruiting_companies', 'alumni_success_stories', 'salary_information',
            'faqs', 'student_reviews', 'featured', 'popular', 'top_rated', 'new_course', 'trending', 'most_applied'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Course title', 'class': 'form-input'}),
            'slug': forms.TextInput(attrs={'placeholder': 'course-slug', 'class': 'form-input'}),
            'department': forms.Select(attrs={'class': 'form-input'}),
            'degree_type': forms.TextInput(attrs={'placeholder': 'B.Tech / MBA / BCA', 'class': 'form-input'}),
            'course_code': forms.TextInput(attrs={'placeholder': 'CS101', 'class': 'form-input'}),
            'duration': forms.TextInput(attrs={'placeholder': '4 Years', 'class': 'form-input'}),
            'total_seats': forms.NumberInput(attrs={'class': 'form-input'}),
            'eligibility': forms.TextInput(attrs={'placeholder': '12th Pass / Graduation', 'class': 'form-input'}),
            'annual_fees': forms.TextInput(attrs={'placeholder': '₹1,20,000', 'class': 'form-input'}),
            'admission_status': forms.Select(attrs={'class': 'form-input'}),
            'rating': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.1'}),
            'reviews_count': forms.NumberInput(attrs={'class': 'form-input'}),
            'short_description': forms.Textarea(attrs={'placeholder': 'Short description', 'rows': 3, 'class': 'form-input'}),
            'key_subjects': forms.Textarea(attrs={'placeholder': 'Subjects', 'rows': 3, 'class': 'form-input'}),
            'career_opportunities': forms.Textarea(attrs={'placeholder': 'Career opportunities', 'rows': 3, 'class': 'form-input'}),
            'placement_percentage': forms.TextInput(attrs={'placeholder': '92%', 'class': 'form-input'}),
            'highest_package': forms.TextInput(attrs={'placeholder': '₹18 LPA', 'class': 'form-input'}),
            'average_package': forms.TextInput(attrs={'placeholder': '₹7.5 LPA', 'class': 'form-input'}),
            'internship_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'brochure': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'syllabus': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'overview': forms.Textarea(attrs={'placeholder': 'Course overview', 'rows': 4, 'class': 'form-input'}),
            'about_course': forms.Textarea(attrs={'placeholder': 'About the course', 'rows': 4, 'class': 'form-input'}),
            'semester_wise_syllabus': forms.Textarea(attrs={'placeholder': 'Semester-wise syllabus', 'rows': 5, 'class': 'form-input'}),
            'curriculum': forms.Textarea(attrs={'placeholder': 'Curriculum details', 'rows': 4, 'class': 'form-input'}),
            'faculty_members': forms.Textarea(attrs={'placeholder': 'Faculty members', 'rows': 3, 'class': 'form-input'}),
            'labs': forms.Textarea(attrs={'placeholder': 'Labs and infrastructure', 'rows': 3, 'class': 'form-input'}),
            'projects': forms.Textarea(attrs={'placeholder': 'Projects', 'rows': 3, 'class': 'form-input'}),
            'certifications': forms.Textarea(attrs={'placeholder': 'Certifications', 'rows': 3, 'class': 'form-input'}),
            'placement_details': forms.Textarea(attrs={'placeholder': 'Placement details', 'rows': 4, 'class': 'form-input'}),
            'recruiting_companies': forms.Textarea(attrs={'placeholder': 'Recruiting companies', 'rows': 3, 'class': 'form-input'}),
            'alumni_success_stories': forms.Textarea(attrs={'placeholder': 'Alumni success', 'rows': 3, 'class': 'form-input'}),
            'salary_information': forms.Textarea(attrs={'placeholder': 'Salary information', 'rows': 3, 'class': 'form-input'}),
            'faqs': forms.Textarea(attrs={'placeholder': 'FAQ content', 'rows': 4, 'class': 'form-input'}),
            'student_reviews': forms.Textarea(attrs={'placeholder': 'Student reviews', 'rows': 4, 'class': 'form-input'}),
        }


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description', 'head', 'icon']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Department name', 'class': 'form-input'}),
            'description': forms.Textarea(attrs={'placeholder': 'Department description', 'rows': 4, 'class': 'form-input'}),
            'head': forms.TextInput(attrs={'placeholder': 'Head of department', 'class': 'form-input'}),
            'icon': forms.TextInput(attrs={'placeholder': 'fa-layer-group', 'class': 'form-input'}),
        }


class FacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = ['first_name', 'last_name', 'department', 'title', 'bio', 'photo']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'First name', 'class': 'form-input'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last name', 'class': 'form-input'}),
            'department': forms.Select(attrs={'class': 'form-input'}),
            'title': forms.TextInput(attrs={'placeholder': 'Title', 'class': 'form-input'}),
            'bio': forms.Textarea(attrs={'placeholder': 'Biography', 'rows': 4, 'class': 'form-input'}),
        }


class CollegeForm(forms.ModelForm):
    class Meta:
        model = College
        fields = [
            'name', 'slug', 'logo', 'image', 'naac_grade', 'nirf_rank', 'tuition_fees',
            'placement_percentage', 'rating', 'overview', 'facilities', 'placements',
            'faculty_strength', 'scholarships', 'hostel', 'admission_process', 'cutoff',
            'location', 'map_url', 'departments', 'courses', 'featured', 'popular'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'College name', 'class': 'form-input'}),
            'slug': forms.TextInput(attrs={'placeholder': 'college-slug', 'class': 'form-input'}),
            'logo': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'naac_grade': forms.TextInput(attrs={'placeholder': 'A++', 'class': 'form-input'}),
            'nirf_rank': forms.TextInput(attrs={'placeholder': '12', 'class': 'form-input'}),
            'tuition_fees': forms.TextInput(attrs={'placeholder': '₹2.5 Lakh', 'class': 'form-input'}),
            'placement_percentage': forms.TextInput(attrs={'placeholder': '94%', 'class': 'form-input'}),
            'rating': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.1'}),
            'overview': forms.Textarea(attrs={'rows': 4, 'class': 'form-input'}),
            'facilities': forms.Textarea(attrs={'rows': 4, 'class': 'form-input'}),
            'placements': forms.Textarea(attrs={'rows': 4, 'class': 'form-input'}),
            'faculty_strength': forms.TextInput(attrs={'placeholder': '450+', 'class': 'form-input'}),
            'scholarships': forms.Textarea(attrs={'rows': 3, 'class': 'form-input'}),
            'hostel': forms.Textarea(attrs={'rows': 3, 'class': 'form-input'}),
            'admission_process': forms.Textarea(attrs={'rows': 4, 'class': 'form-input'}),
            'cutoff': forms.Textarea(attrs={'rows': 3, 'class': 'form-input'}),
            'location': forms.TextInput(attrs={'placeholder': 'City, State', 'class': 'form-input'}),
            'map_url': forms.URLInput(attrs={'placeholder': 'https://maps.google.com/...', 'class': 'form-input'}),
            'departments': forms.SelectMultiple(attrs={'class': 'form-input'}),
            'courses': forms.SelectMultiple(attrs={'class': 'form-input'}),
        }


class CollegeGalleryForm(forms.ModelForm):
    class Meta:
        model = CollegeGallery
        fields = ['college', 'image', 'caption']
        widgets = {
            'college': forms.Select(attrs={'class': 'form-input'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'caption': forms.TextInput(attrs={'placeholder': 'Image caption', 'class': 'form-input'}),
        }


class AdminRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'form-input'}))
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'First name', 'class': 'form-input'}))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Last name', 'class': 'form-input'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']


class NewsletterForm(forms.ModelForm):
    class Meta:
        model = NewsletterSubscription
        fields = ['email']
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email', 'class': 'form-input'}),
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your name', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your email', 'class': 'form-input'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Subject', 'class': 'form-input'}),
            'message': forms.Textarea(attrs={'placeholder': 'Your message', 'rows': 5, 'class': 'form-input'}),
        }


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'time', 'location', 'image', 'is_upcoming']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Event title', 'class': 'form-input'}),
            'description': forms.Textarea(attrs={'placeholder': 'Event description', 'rows': 4, 'class': 'form-input'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
            'time': forms.TextInput(attrs={'placeholder': '10:00 AM', 'class': 'form-input'}),
            'location': forms.TextInput(attrs={'placeholder': 'Main Auditorium', 'class': 'form-input'}),
        }


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = ['student_name', 'course_name', 'content', 'photo', 'rating', 'is_featured']
        widgets = {
            'student_name': forms.TextInput(attrs={'placeholder': 'Student name', 'class': 'form-input'}),
            'course_name': forms.TextInput(attrs={'placeholder': 'Course name', 'class': 'form-input'}),
            'content': forms.Textarea(attrs={'placeholder': 'Testimonial content', 'rows': 4, 'class': 'form-input'}),
            'rating': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 5}),
        }
