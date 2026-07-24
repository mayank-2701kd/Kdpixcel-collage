from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from .models import (
    Course, Department, Faculty, AdmissionInquiry, Profile, College, CollegeGallery,
    Event, Testimonial, Recruiter, NewsletterSubscription, ContactMessage,
    StudentAppliedCourse, StudentWishlist, Notification
)
from .forms import (
    AdmissionForm,
    StudentRegistrationForm,
    FacultyRegistrationForm,
    AdminRegistrationForm,
    LoginForm,
    UserUpdateForm,
    ProfileUpdateForm,
    CourseForm,
    DepartmentForm,
    FacultyForm,
    NewsletterForm,
    ContactForm,
)
from .decorators import role_required
import csv


def _parse_course_fee(value):
    if not value:
        return 0
    digits = ''.join(char for char in value if char.isdigit())
    return int(digits) if digits else 0


def home(request):
    featured_courses = Course.objects.select_related('department').filter(featured=True)[:4]
    featured_departments = Department.objects.all()[:6]
    featured_faculty = Faculty.objects.select_related('department').all()[:4]
    featured_colleges = College.objects.prefetch_related('departments', 'courses').filter(featured=True)[:4]
    testimonials = Testimonial.objects.filter(is_featured=True)[:3]
    events = Event.objects.filter(is_upcoming=True)[:4]
    recruiters = Recruiter.objects.filter(is_active=True)[:8]
    popular_courses = Course.objects.filter(popular=True).select_related('department')[:6]
    newsletter_form = NewsletterForm()

    return render(request, 'core/home.html', {
        'featured_courses': featured_courses,
        'featured_departments': featured_departments,
        'featured_faculty': featured_faculty,
        'featured_colleges': featured_colleges,
        'testimonials': testimonials,
        'events': events,
        'recruiters': recruiters,
        'popular_courses': popular_courses,
        'newsletter_form': newsletter_form,
    })


def about(request):
    return render(request, 'core/about.html')


def courses(request):
    queryset = Course.objects.select_related('department').all()

    q = request.GET.get('q', '').strip()
    department = request.GET.get('department', '')
    degree = request.GET.get('degree', '')
    duration = request.GET.get('duration', '')
    fees = request.GET.get('fees', '')
    eligibility = request.GET.get('eligibility', '')
    status = request.GET.get('status', '')
    rating = request.GET.get('rating', '')
    sort = request.GET.get('sort', 'popularity')

    if q:
        queryset = queryset.filter(
            Q(title__icontains=q)
            | Q(department__name__icontains=q)
            | Q(degree_type__icontains=q)
            | Q(course_code__icontains=q)
        )

    if department:
        queryset = queryset.filter(department_id=department)

    if degree:
        queryset = queryset.filter(degree_type__icontains=degree)

    if duration:
        queryset = queryset.filter(duration__icontains=duration)

    if eligibility:
        queryset = queryset.filter(eligibility__icontains=eligibility)

    if status:
        queryset = queryset.filter(admission_status=status)

    if rating:
        queryset = queryset.filter(rating__gte=float(rating))

    course_list = list(queryset)

    if fees:
        if fees == 'under-2l':
            course_list = [course for course in course_list if _parse_course_fee(course.annual_fees) < 200000]
        elif fees == '2l-5l':
            course_list = [course for course in course_list if 200000 <= _parse_course_fee(course.annual_fees) <= 500000]
        elif fees == '5l-10l':
            course_list = [course for course in course_list if 500000 <= _parse_course_fee(course.annual_fees) <= 1000000]
        elif fees == '10l-plus':
            course_list = [course for course in course_list if _parse_course_fee(course.annual_fees) > 1000000]

    if sort == 'newest':
        course_list = sorted(course_list, key=lambda course: course.pk, reverse=True)
    elif sort == 'fees_low':
        course_list = sorted(course_list, key=lambda course: _parse_course_fee(course.annual_fees))
    elif sort == 'fees_high':
        course_list = sorted(course_list, key=lambda course: _parse_course_fee(course.annual_fees), reverse=True)
    elif sort == 'rating':
        course_list = sorted(course_list, key=lambda course: course.rating, reverse=True)
    else:
        course_list = sorted(course_list, key=lambda course: (course.rating, course.reviews_count), reverse=True)

    paginator = Paginator(course_list, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    departments = Department.objects.all()
    featured_courses = Course.objects.filter(featured=True).select_related('department')[:4]
    popular_courses = Course.objects.filter(popular=True).select_related('department')[:4]
    top_rated_courses = Course.objects.filter(top_rated=True).select_related('department')[:4]
    new_courses = Course.objects.filter(new_course=True).select_related('department')[:4]
    trending_courses = Course.objects.filter(trending=True).select_related('department')[:4]
    most_applied_courses = Course.objects.filter(most_applied=True).select_related('department')[:4]

    return render(request, 'core/courses.html', {
        'courses': page_obj,
        'departments': departments,
        'featured_courses': featured_courses,
        'popular_courses': popular_courses,
        'top_rated_courses': top_rated_courses,
        'new_courses': new_courses,
        'trending_courses': trending_courses,
        'most_applied_courses': most_applied_courses,
        'q': q,
        'department': department,
        'degree': degree,
        'duration': duration,
        'fees': fees,
        'eligibility': eligibility,
        'status': status,
        'rating': rating,
        'sort': sort,
    })


def departments(request):
    departments = Department.objects.all()
    return render(request, 'core/departments.html', {'departments': departments})


def colleges(request):
    queryset = College.objects.prefetch_related('departments', 'courses').all()

    q = request.GET.get('q', '').strip()
    department = request.GET.get('department', '')
    rating = request.GET.get('rating', '')
    sort = request.GET.get('sort', 'rating')

    if q:
        queryset = queryset.filter(
            Q(name__icontains=q)
            | Q(location__icontains=q)
            | Q(naac_grade__icontains=q)
        )

    if department:
        queryset = queryset.filter(departments__id=department)

    if rating:
        queryset = queryset.filter(rating__gte=float(rating))

    if sort == 'fees_low':
        queryset = queryset.order_by('tuition_fees')
    elif sort == 'fees_high':
        queryset = queryset.order_by('-tuition_fees')
    elif sort == 'name':
        queryset = queryset.order_by('name')
    else:
        queryset = queryset.order_by('-rating', '-placement_percentage')

    paginator = Paginator(queryset.distinct(), 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'core/colleges.html', {
        'colleges': page_obj,
        'departments': Department.objects.all(),
        'q': q,
        'department': department,
        'rating': rating,
        'sort': sort,
    })


def college_detail(request, slug):
    college = get_object_or_404(
        College.objects.prefetch_related('departments', 'courses', 'gallery'),
        slug=slug,
    )
    related_colleges = College.objects.exclude(pk=college.pk).filter(popular=True)[:4]
    return render(request, 'core/college_detail.html', {
        'college': college,
        'related_colleges': related_colleges,
    })


def faculty(request):
    faculty = Faculty.objects.select_related('department').all()
    return render(request, 'core/faculty.html', {'faculty': faculty})


def admissions(request):
    form = AdmissionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Thank you! Your admission inquiry has been submitted successfully.')
        return redirect('core:admissions')
    return render(request, 'core/admissions.html', {'form': form})


def course_detail(request, slug):
    course = get_object_or_404(Course.objects.select_related('department'), slug=slug)
    related_courses = Course.objects.filter(department=course.department).exclude(pk=course.pk).select_related('department')[:4]
    form = AdmissionForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Thank you! Your inquiry for {course.title} has been submitted successfully.')
        return redirect('core:course-detail', slug=course.slug)

    return render(request, 'core/course_detail.html', {
        'course': course,
        'related_courses': related_courses,
        'form': form,
    })


def contact(request):
    return render(request, 'core/contact.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    form = LoginForm(request=request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, f"Welcome back, {user.first_name or user.username}!")
        return redirect('core:dashboard')

    return render(request, 'core/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been signed out successfully.')
    return redirect('core:home')


def student_register(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    form = StudentRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        user.profile.role = Profile.ROLE_STUDENT
        user.profile.phone = form.cleaned_data.get('phone', '')
        user.profile.course = form.cleaned_data.get('course')
        user.profile.save()
        login(request, user)
        messages.success(request, 'Student account created successfully. Welcome aboard!')
        return redirect('core:student-dashboard')

    return render(request, 'core/register.html', {
        'form': form,
        'title': 'Student Sign Up',
        'description': 'Create a student account to access course materials, enrollment details, and campus announcements.',
    })


def faculty_register(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')

    form = FacultyRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        user.profile.role = Profile.ROLE_FACULTY
        user.profile.phone = form.cleaned_data.get('phone', '')
        user.profile.department = form.cleaned_data.get('department')
        user.profile.bio = form.cleaned_data.get('bio', '')
        user.profile.save()
        login(request, user)
        messages.success(request, 'Faculty account created successfully. Welcome aboard!')
        return redirect('core:faculty-dashboard')

    return render(request, 'core/register.html', {
        'form': form,
        'title': 'Faculty Sign Up',
        'description': 'Create a faculty account to manage classes, review student information, and coordinate with departments.',
    })


def admin_register(request):
    admin_exists = Profile.objects.filter(role=Profile.ROLE_ADMIN).exists()
    if admin_exists and (not request.user.is_authenticated or request.user.profile.role != Profile.ROLE_ADMIN):
        raise PermissionDenied('Only admin users can create another admin.')

    if request.user.is_authenticated and request.user.profile.role == Profile.ROLE_ADMIN:
        allowed_label = 'Create Additional Admin Account'
    else:
        allowed_label = 'Create Initial Admin Account'

    form = AdminRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        user.profile.role = Profile.ROLE_ADMIN
        user.is_staff = True
        user.save()
        user.profile.save()
        login(request, user)
        messages.success(request, 'Admin account created successfully. You can now manage the platform.')
        return redirect('core:admin-dashboard')

    return render(request, 'core/register.html', {
        'form': form,
        'title': allowed_label,
        'description': 'Create an admin account to manage students, faculty, courses, and admissions from a secure dashboard.',
    })


def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('core:login')

    role = request.user.profile.role
    if role == Profile.ROLE_STUDENT:
        return redirect('core:student-dashboard')
    if role == Profile.ROLE_FACULTY:
        return redirect('core:faculty-dashboard')
    if role == Profile.ROLE_ADMIN:
        return redirect('core:admin-dashboard')

    raise PermissionDenied('User role is not valid for dashboard access.')


@login_required
@role_required(Profile.ROLE_STUDENT)
def student_dashboard(request):
    profile = request.user.profile
    enrolled_course = profile.course
    suggested_courses = Course.objects.exclude(id=enrolled_course.id)[:4] if enrolled_course else Course.objects.all()[:4]
    return render(request, 'core/student_dashboard.html', {
        'profile': profile,
        'enrolled_course': enrolled_course,
        'suggested_courses': suggested_courses,
    })


@login_required
@role_required(Profile.ROLE_FACULTY)
def faculty_dashboard(request):
    profile = request.user.profile
    department = profile.department
    department_courses = Course.objects.filter(department=department) if department else Course.objects.none()
    faculty_record = Faculty.objects.filter(first_name=request.user.first_name, last_name=request.user.last_name).first()
    return render(request, 'core/faculty_dashboard.html', {
        'profile': profile,
        'department_courses': department_courses,
        'faculty_record': faculty_record,
    })


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_dashboard(request):
    student_count = Profile.objects.filter(role=Profile.ROLE_STUDENT).count()
    faculty_count = Profile.objects.filter(role=Profile.ROLE_FACULTY).count()
    course_count = Course.objects.count()
    department_count = Department.objects.count()
    inquiry_count = AdmissionInquiry.objects.count()
    return render(request, 'core/admin_dashboard.html', {
        'student_count': student_count,
        'faculty_count': faculty_count,
        'course_count': course_count,
        'department_count': department_count,
        'inquiry_count': inquiry_count,
    })


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_manage_users(request):
    students = Profile.objects.filter(role=Profile.ROLE_STUDENT).select_related('user', 'course', 'department')
    faculty = Profile.objects.filter(role=Profile.ROLE_FACULTY).select_related('user', 'course', 'department')
    admins = Profile.objects.filter(role=Profile.ROLE_ADMIN).select_related('user')
    return render(request, 'core/admin_users.html', {
        'students': students,
        'faculty': faculty,
        'admins': admins,
    })


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_user_edit(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    user_form = UserUpdateForm(request.POST or None, instance=profile.user)
    profile_form = ProfileUpdateForm(request.POST or None, instance=profile)
    if request.method == 'POST' and user_form.is_valid() and profile_form.is_valid():
        user_form.save()
        profile_form.save()
        messages.success(request, 'User updated successfully.')
        return redirect('core:admin-users')
    return render(request, 'core/admin_user_form.html', {
        'user_form': user_form,
        'profile_form': profile_form,
        'profile': profile,
        'action': 'Edit User',
    })


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_user_delete(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == 'POST':
        if profile.user == request.user:
            messages.error(request, 'You cannot delete your own account from this dashboard.')
        else:
            profile.user.delete()
            messages.success(request, 'User deleted successfully.')
    return redirect('core:admin-users')


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_inquiries(request):
    inquiries = AdmissionInquiry.objects.order_by('-submitted_at')
    return render(request, 'core/admin_inquiries.html', {'inquiries': inquiries})


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_courses(request):
    form = CourseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Course added successfully.')
        return redirect('core:admin-courses')
    courses = Course.objects.select_related('department').all()
    return render(request, 'core/admin_courses.html', {
        'form': form,
        'courses': courses,
    })


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_departments(request):
    form = DepartmentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department added successfully.')
        return redirect('core:admin-departments')
    departments = Department.objects.all()
    return render(request, 'core/admin_departments.html', {
        'form': form,
        'departments': departments,
    })


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_faculty(request):
    form = FacultyForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Faculty member added successfully.')
        return redirect('core:admin-faculty')
    faculty_members = Faculty.objects.select_related('department').all()
    return render(request, 'core/admin_faculty.html', {
        'form': form,
        'faculty_members': faculty_members,
    })


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, instance=course)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Course updated successfully.')
        return redirect('core:admin-courses')
    return render(request, 'core/admin_course_form.html', {'form': form, 'course': course, 'action': 'Edit Course'})


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully.')
    return redirect('core:admin-courses')


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_department_edit(request, pk):
    department = get_object_or_404(Department, pk=pk)
    form = DepartmentForm(request.POST or None, instance=department)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department updated successfully.')
        return redirect('core:admin-departments')
    return render(request, 'core/admin_department_form.html', {'form': form, 'department': department, 'action': 'Edit Department'})


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        department.delete()
        messages.success(request, 'Department deleted successfully.')
    return redirect('core:admin-departments')


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_faculty_edit(request, pk):
    faculty_member = get_object_or_404(Faculty, pk=pk)
    form = FacultyForm(request.POST or None, request.FILES or None, instance=faculty_member)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Faculty member updated successfully.')
        return redirect('core:admin-faculty')
    return render(request, 'core/admin_faculty_form.html', {'form': form, 'faculty_member': faculty_member, 'action': 'Edit Faculty Member'})


@login_required
@role_required(Profile.ROLE_ADMIN)
def admin_faculty_delete(request, pk):
    faculty_member = get_object_or_404(Faculty, pk=pk)
    if request.method == 'POST':
        faculty_member.delete()
        messages.success(request, 'Faculty member deleted successfully.')
    return redirect('core:admin-faculty')


@login_required
def profile_view(request):
    return render(request, 'core/profile.html', {
        'profile': request.user.profile,
    })


@login_required
def profile_edit(request):
    user_form = UserUpdateForm(request.POST or None, instance=request.user)
    profile_form = ProfileUpdateForm(request.POST or None, instance=request.user.profile)

    if request.method == 'POST' and user_form.is_valid() and profile_form.is_valid():
        user_form.save()
        profile_form.save()
        messages.success(request, 'Your profile has been updated successfully.')
        return redirect('core:profile')

    return render(request, 'core/profile_edit.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })


def newsletter_subscribe(request):
    """Handle newsletter subscription via AJAX."""
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Subscribed successfully!'})
            messages.success(request, 'Thank you for subscribing!')
            return redirect('core:home')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    return redirect('core:home')


def contact_submit(request):
    """Handle contact form submission."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent. We will get back to you soon!')
            return redirect('core:contact')
    return redirect('core:contact')


@login_required
def toggle_wishlist(request):
    """Toggle course wishlist via AJAX."""
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        course_id = request.POST.get('course_id')
        course = get_object_or_404(Course, pk=course_id)
        wishlist_item = StudentWishlist.objects.filter(student=request.user, course=course)
        if wishlist_item.exists():
            wishlist_item.delete()
            return JsonResponse({'status': 'removed'})
        else:
            StudentWishlist.objects.create(student=request.user, course=course)
            return JsonResponse({'status': 'added'})
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def my_wishlist(request):
    """View student wishlist."""
    wishlist_items = StudentWishlist.objects.filter(student=request.user).select_related('course__department')
    return render(request, 'core/wishlist.html', {'wishlist_items': wishlist_items})
