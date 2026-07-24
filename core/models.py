from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.text import slugify
from django.utils import timezone


class Department(models.Model):
    """Academic departments that organize programs, faculty, and student enrollment."""
    name = models.CharField(max_length=120)
    description = models.TextField()
    head = models.CharField(max_length=120)
    icon = models.CharField(max_length=50, blank=True, default='fa-layer-group')

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Course(models.Model):
    STATUS_OPEN = 'Open'
    STATUS_CLOSED = 'Closed'
    STATUS_CHOICES = [
        (STATUS_OPEN, 'Open'),
        (STATUS_CLOSED, 'Closed'),
    ]

    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True, blank=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    degree_type = models.CharField(max_length=40, blank=True)
    course_code = models.CharField(max_length=40, blank=True)
    duration = models.CharField(max_length=80, blank=True)
    total_seats = models.PositiveIntegerField(default=0)
    eligibility = models.CharField(max_length=200, blank=True)
    annual_fees = models.CharField(max_length=60, blank=True)
    admission_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_OPEN)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5)
    reviews_count = models.PositiveIntegerField(default=0)
    short_description = models.TextField(blank=True)
    key_subjects = models.TextField(blank=True)
    career_opportunities = models.TextField(blank=True)
    placement_percentage = models.CharField(max_length=60, blank=True)
    highest_package = models.CharField(max_length=60, blank=True)
    average_package = models.CharField(max_length=60, blank=True)
    internship_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='courses/', blank=True, null=True)
    brochure = models.FileField(upload_to='course_brochures/', blank=True, null=True)
    syllabus = models.FileField(upload_to='course_syllabus/', blank=True, null=True)
    overview = models.TextField(blank=True)
    about_course = models.TextField(blank=True)
    semester_wise_syllabus = models.TextField(blank=True)
    curriculum = models.TextField(blank=True)
    faculty_members = models.TextField(blank=True)
    labs = models.TextField(blank=True)
    projects = models.TextField(blank=True)
    certifications = models.TextField(blank=True)
    placement_details = models.TextField(blank=True)
    recruiting_companies = models.TextField(blank=True)
    alumni_success_stories = models.TextField(blank=True)
    salary_information = models.TextField(blank=True)
    faqs = models.TextField(blank=True)
    student_reviews = models.TextField(blank=True)
    featured = models.BooleanField(default=False)
    popular = models.BooleanField(default=False)
    top_rated = models.BooleanField(default=False)
    new_course = models.BooleanField(default=False)
    trending = models.BooleanField(default=False)
    most_applied = models.BooleanField(default=False)

    @property
    def seats(self):
        return self.total_seats

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-rating']


class College(models.Model):
    """Premium college profile used for portal-style college discovery and details pages."""
    name = models.CharField(max_length=160)
    slug = models.SlugField(unique=True, blank=True)
    logo = models.ImageField(upload_to='college_logos/', blank=True, null=True)
    image = models.ImageField(upload_to='college_images/', blank=True, null=True)
    naac_grade = models.CharField(max_length=20, blank=True)
    nirf_rank = models.CharField(max_length=40, blank=True)
    tuition_fees = models.CharField(max_length=60, blank=True)
    placement_percentage = models.CharField(max_length=60, blank=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5)
    overview = models.TextField(blank=True)
    facilities = models.TextField(blank=True)
    placements = models.TextField(blank=True)
    faculty_strength = models.CharField(max_length=80, blank=True)
    scholarships = models.TextField(blank=True)
    hostel = models.TextField(blank=True)
    admission_process = models.TextField(blank=True)
    cutoff = models.TextField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    map_url = models.CharField(max_length=500, blank=True)
    departments = models.ManyToManyField(Department, related_name='colleges', blank=True)
    courses = models.ManyToManyField(Course, related_name='colleges', blank=True)
    featured = models.BooleanField(default=False)
    popular = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class CollegeGallery(models.Model):
    """Additional gallery records for the college details experience."""
    college = models.ForeignKey(College, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='college_gallery/')
    caption = models.CharField(max_length=160, blank=True)

    def __str__(self):
        return f"{self.college.name} gallery"


class Faculty(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='faculty')
    title = models.CharField(max_length=120)
    bio = models.TextField()
    photo = models.ImageField(upload_to='faculty/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class AdmissionInquiry(models.Model):
    full_name = models.CharField(max_length=140)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    desired_course = models.CharField(max_length=140)
    message = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Inquiry from {self.full_name}"


class Profile(models.Model):
    ROLE_STUDENT = 'student'
    ROLE_FACULTY = 'faculty'
    ROLE_ADMIN = 'admin'
    ROLE_CHOICES = [
        (ROLE_STUDENT, 'Student'),
        (ROLE_FACULTY, 'Faculty'),
        (ROLE_ADMIN, 'Admin'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=16, choices=ROLE_CHOICES, default=ROLE_STUDENT)
    phone = models.CharField(max_length=30, blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"


class Event(models.Model):
    """Upcoming events on campus."""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateField()
    time = models.CharField(max_length=50, blank=True)
    location = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    is_upcoming = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['date']


class Testimonial(models.Model):
    """Student testimonials for the homepage."""
    student_name = models.CharField(max_length=120)
    course_name = models.CharField(max_length=120, blank=True)
    content = models.TextField()
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.PositiveIntegerField(default=5)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Testimonial by {self.student_name}"


class Recruiter(models.Model):
    """Top recruiting companies."""
    name = models.CharField(max_length=120)
    logo = models.ImageField(upload_to='recruiters/', blank=True, null=True)
    website = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class NewsletterSubscription(models.Model):
    """Newsletter email subscriptions."""
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.email


class ContactMessage(models.Model):
    """Contact form messages."""
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"Message from {self.name}"


class StudentAppliedCourse(models.Model):
    """Tracks which courses students have applied to."""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applied_courses')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='applications')
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=30, default='Applied')

    def __str__(self):
        return f"{self.student.username} -> {self.course.title}"


class StudentWishlist(models.Model):
    """Student course wishlist."""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='wishlisted_by')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['student', 'course']

    def __str__(self):
        return f"{self.student.username} wishlisted {self.course.title}"


class Notification(models.Model):
    """System notifications for users."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField(blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}: {self.title}"

    class Meta:
        ordering = ['-created_at']


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    instance.profile.save()
