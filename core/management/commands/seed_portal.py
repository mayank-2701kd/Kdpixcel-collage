from django.core.management.base import BaseCommand
from django.utils.text import slugify

from core.models import Course, Department, Faculty, College


class Command(BaseCommand):
    help = 'Seed the college portal with realistic demo content for departments, courses, faculty, and colleges.'

    def handle(self, *args, **options):
        departments = [
            ('Computer Science & Engineering', 'Advanced software engineering, AI, data systems, and emerging technologies.', 'Dr. Meera Jain'),
            ('Business Administration', 'Industry-driven management education with leadership, analytics, and entrepreneurship streams.', 'Prof. Rahul Singh'),
            ('Electronics & Communication', 'Strong academic focus on embedded systems, signal processing, IoT, and communications research.', 'Dr. Kavita Verma'),
            ('Applied Sciences', 'Physics, chemistry, mathematics, and interdisciplinary research for modern engineering excellence.', 'Prof. Neha Sharma'),
        ]

        dept_objects = []
        for name, description, head in departments:
            dept, _ = Department.objects.get_or_create(name=name, defaults={'description': description, 'head': head})
            dept_objects.append(dept)

        course_payload = [
            ('B.Tech in Computer Science', 'B.Tech', 'CS101', '4 Years', 240, '12th Pass with PCM', '₹2,40,000', 'Open', 4.8, 210, 'Software engineering, AI, cloud, databases', 'Top technology roles and product careers', '92%', '₹18 LPA', '₹8.5 LPA', True, 'Cutting-edge engineering program focused on software, AI, and cloud operations.', 'Data Structures, Artificial Intelligence, Cloud Computing', 'Software Development, AI, Data Science, DevOps', 'Cybersecurity Labs, IoT Studio, Cloud Sandbox', 'Mini Projects, Capstone, Research Track', 'AWS, Azure, Google Cloud Certifications', 'Placement support with startup and corporate recruiters', 'Industry mentors and paid internships', 'Popular engineering track for modern careers'),
            ('MBA in Business Analytics', 'MBA', 'BA204', '2 Years', 120, 'Graduation in any discipline', '₹4,80,000', 'Open', 4.6, 148, 'Strategy, analytics, finance', 'Leadership roles in consulting, finance and tech', '89%', '₹16 LPA', '₹7.1 LPA', True, 'Career-focused management education with analytics and corporate communication.', 'Marketing Analytics, Financial Modelling, Strategy', 'Product Management, Consulting, Analytics', 'Business Simulation Lab, Analytics Centre', 'Case Studies, Startup Incubator', 'Lean Six Sigma, Tableau', 'Strong internship network and corporate planning', 'Placement support and mentorship', 'In-demand MBA option with practical analytics focus'),
            ('B.Tech in Electronics', 'B.Tech', 'EC310', '4 Years', 180, '12th Pass with PCM', '₹2,85,000', 'Open', 4.5, 124, 'Embedded systems, control systems, IoT', 'Embedded development and telecom roles', '88%', '₹14 LPA', '₹6.8 LPA', True, 'Electronics program emphasizing design, communication, and practical systems.', 'Embedded Systems, VLSI, Communication', 'Telecom, Robotics, IoT', 'Communication Lab, Robotics Lab', 'Signal Processing Projects', 'Cisco Networking Certification', 'Industry internships and research projects', 'Hands-on learning across hardware and software', 'Strong foundation for next-generation connected systems'),
            ('B.Sc. in Data Science', 'B.Sc.', 'DS115', '3 Years', 160, '12th Pass with Math/Statistics', '₹1,90,000', 'Open', 4.7, 96, 'Statistics, Python, analytics', 'Data and analytics careers for business and research', '90%', '₹12 LPA', '₹5.9 LPA', True, 'Interdisciplinary data science program with business and technical depth.', 'Applied Statistics, Python, Visualization', 'Data Analyst, BI Analyst, Research Associate', 'Analytics Lab, Data Studio', 'AI and Forecasting Projects', 'Power BI and Python Certification', 'Campus placement and analytics internship support', 'Career-oriented and fast-growing discipline', 'Strong student outcomes in analytics roles'),
        ]

        created_courses = []
        for values in course_payload:
            title, degree_type, course_code, duration, total_seats, eligibility, annual_fees, admission_status, rating, reviews_count, key_subjects, career_opportunities, placement_percentage, highest_package, average_package, internship_available, overview, semester_wise_syllabus, curriculum, labs, projects, certifications, placement_details, salary_information, short_description = values
            course, _ = Course.objects.get_or_create(
                title=title,
                defaults={
                    'department': dept_objects[0],
                    'degree_type': degree_type,
                    'course_code': course_code,
                    'duration': duration,
                    'total_seats': total_seats,
                    'eligibility': eligibility,
                    'annual_fees': annual_fees,
                    'admission_status': admission_status,
                    'rating': rating,
                    'reviews_count': reviews_count,
                    'short_description': short_description,
                    'key_subjects': key_subjects,
                    'career_opportunities': career_opportunities,
                    'placement_percentage': placement_percentage,
                    'highest_package': highest_package,
                    'average_package': average_package,
                    'internship_available': internship_available,
                    'overview': overview,
                    'about_course': overview,
                    'semester_wise_syllabus': semester_wise_syllabus,
                    'curriculum': curriculum,
                    'labs': labs,
                    'projects': projects,
                    'certifications': certifications,
                    'placement_details': placement_details,
                    'salary_information': salary_information,
                    'featured': True,
                    'popular': True,
                    'top_rated': True,
                    'new_course': True,
                    'trending': True,
                    'most_applied': True,
                },
            )
            if course.department_id is None:
                course.department = dept_objects[0]
            created_courses.append(course)

        course_map = {
            'Computer Science': created_courses[0],
            'MBA Analytics': created_courses[1],
            'Electronics': created_courses[2],
            'Data Science': created_courses[3],
        }

        Faculty.objects.get_or_create(
            first_name='Dr. Meera', last_name='Jain',
            defaults={'department': dept_objects[0], 'title': 'Professor & HOD', 'bio': 'Leads the computer science department with a focus on modern software engineering and applied AI.'}
        )
        Faculty.objects.get_or_create(
            first_name='Prof. Rahul', last_name='Singh',
            defaults={'department': dept_objects[1], 'title': 'Executive MBA Mentor', 'bio': 'Supports management students with consultation, strategy, and business intelligence mentorship.'}
        )
        Faculty.objects.get_or_create(
            first_name='Dr. Kavita', last_name='Verma',
            defaults={'department': dept_objects[2], 'title': 'Electronics Faculty', 'bio': 'Guides electronics labs, project delivery, and research-oriented learning experiences.'}
        )

        college_data = [
            ('KDPIXCEL COLLAGE Institute of Technology', 'A++', 'Rank 12', '₹2.8 Lakh', '94%', 4.8, 'A technology-led campus focused on engineering, internship support, and next-generation placement pathways.', 'Smart classrooms, innovation hub, research labs, sports complex, and career mentoring.', 'Industry-linked placement support with 350+ recruiters and strong startup partnerships.', '480+', 'Merit and need-based scholarships, alumni grants and innovation awards.', 'High-quality hostel facilities with 24/7 support and secure campus access.', 'Register online, submit documents, attend counseling and fee confirmation.', 'B.Tech cutoffs remain highly competitive with merit-led admissions.', 'Mumbai, Maharashtra', dept_objects[0], dept_objects[2]),
            ('Northstar School of Business', 'A+', 'Rank 25', '₹4.2 Lakh', '89%', 4.6, 'A premium management campus delivering leadership, analytics, and business strategy education.', 'Executive labs, case rooms, incubation support, and corporate networking spaces.', 'Consulting, analytics, and product management outcomes with strong corporate tie-ups.', '320+', 'Merit scholarships, leadership grants, and entrepreneur support funds.', 'Premium residential facilities for management students and international immersion support.', 'Submit profile, complete interview, verify documents and finalize admission.', 'Top-performing students receive preference in analytics and consulting tracks.', 'Delhi, India', dept_objects[1], None),
            ('BluePeak Institute of Science', 'A', 'Rank 41', '₹1.9 Lakh', '87%', 4.5, 'A research-led science campus that strengthens analytics, innovation, and emerging-tech pathways.', 'Interdisciplinary labs, data studio, research rooms, and student mentorship support.', 'Strong placement outcomes in analytics, R&D, and scientific research sectors.', '210+', 'Academic merit scholarships and science research grants.', 'Comfortable hostel and student support services for newer learners.', 'Participate in counseling, upload documents, and complete eligibility screening.', 'Admission decisions are based on board score, aptitude, and department benchmarks.', 'Jaipur, Rajasthan', dept_objects[3], None),
        ]

        for name, naac_grade, nirf_rank, tuition_fees, placement_percentage, rating, overview, facilities, placements, faculty_strength, scholarships, hostel, admission_process, cutoff, location, dept, other_dept in college_data:
            college, _ = College.objects.get_or_create(
                name=name,
                defaults={
                    'slug': slugify(name),
                    'naac_grade': naac_grade,
                    'nirf_rank': nirf_rank,
                    'tuition_fees': tuition_fees,
                    'placement_percentage': placement_percentage,
                    'rating': rating,
                    'overview': overview,
                    'facilities': facilities,
                    'placements': placements,
                    'faculty_strength': faculty_strength,
                    'scholarships': scholarships,
                    'hostel': hostel,
                    'admission_process': admission_process,
                    'cutoff': cutoff,
                    'location': location,
                    'featured': True,
                    'popular': True,
                },
            )
            college.departments.add(dept)
            if other_dept:
                college.departments.add(other_dept)
            college.courses.add(*created_courses[:2])

        self.stdout.write(self.style.SUCCESS('Seed data created successfully.'))
