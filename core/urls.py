from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('courses/', views.courses, name='courses'),
    path('courses/<slug:slug>/', views.course_detail, name='course-detail'),
    path('colleges/', views.colleges, name='colleges'),
    path('colleges/<slug:slug>/', views.college_detail, name='college-detail'),
    path('departments/', views.departments, name='departments'),
    path('faculty/', views.faculty, name='faculty'),
    path('admissions/', views.admissions, name='admissions'),
    path('contact/', views.contact, name='contact'),

    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/student/', views.student_register, name='student-register'),
    path('register/faculty/', views.faculty_register, name='faculty-register'),
    path('register/admin/', views.admin_register, name='admin-register'),

    # Dashboard routing
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/student/', views.student_dashboard, name='student-dashboard'),
    path('dashboard/faculty/', views.faculty_dashboard, name='faculty-dashboard'),
    path('dashboard/admin/', views.admin_dashboard, name='admin-dashboard'),

    # Admin management
    path('dashboard/admin/users/', views.admin_manage_users, name='admin-users'),
    path('dashboard/admin/users/<int:pk>/edit/', views.admin_user_edit, name='admin-user-edit'),
    path('dashboard/admin/users/<int:pk>/delete/', views.admin_user_delete, name='admin-user-delete'),
    path('dashboard/admin/inquiries/', views.admin_inquiries, name='admin-inquiries'),
    path('dashboard/admin/courses/', views.admin_courses, name='admin-courses'),
    path('dashboard/admin/courses/<int:pk>/edit/', views.admin_course_edit, name='admin-course-edit'),
    path('dashboard/admin/courses/<int:pk>/delete/', views.admin_course_delete, name='admin-course-delete'),
    path('dashboard/admin/departments/', views.admin_departments, name='admin-departments'),
    path('dashboard/admin/departments/<int:pk>/edit/', views.admin_department_edit, name='admin-department-edit'),
    path('dashboard/admin/departments/<int:pk>/delete/', views.admin_department_delete, name='admin-department-delete'),
    path('dashboard/admin/faculty/', views.admin_faculty, name='admin-faculty'),
    path('dashboard/admin/faculty/<int:pk>/edit/', views.admin_faculty_edit, name='admin-faculty-edit'),
    path('dashboard/admin/faculty/<int:pk>/delete/', views.admin_faculty_delete, name='admin-faculty-delete'),

    # Profile
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile-edit'),

    # Extras
    path('wishlist/', views.my_wishlist, name='wishlist'),
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter-subscribe'),
    path('contact/submit/', views.contact_submit, name='contact-submit'),

    # AJAX endpoints
    path('ajax/toggle-wishlist/', views.toggle_wishlist, name='toggle-wishlist'),
]
