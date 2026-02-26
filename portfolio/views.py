from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactForm


def home(request):
    hero = {
        'name': 'Sarib Malek',
        'title': 'Freelance Software Engineer & Backend / Python API Developer',
        'tagline': (
            'A results-driven Freelance Software Engineer & Backend / Python API Developer with 7+ years of '
            'expertise in delivering custom web, mobile, and API solutions to clients worldwide. Specialized '
            'in PHP (Laravel, Symfony), Python (FastAPI, Django), Flutter Mobile Development, SaaS Development, '
            'and Cloud Optimization (AWS), I help businesses build scalable, high-performance applications.\n\n'
            'Expert in building RESTful & async Python APIs with FastAPI and Django REST Framework, integrating '
            'Stripe payment systems, building SaaS platforms, and creating powerful automation scripts & workflows. '
            'Whether you need a new MVP, a complex enterprise system, or maintenance for existing projects, I '
            'deliver high-quality code and reliable results.\n\n'
            'Proficient across the full development lifecycle (SDLC), with solid expertise in Java, Python, and '
            'the full JavaScript stack, along with Agile methodologies, API integrations, database optimization, '
            'and Stripe billing & subscription management.'
        ),
    }

    experiences = [
        {
            'role': 'Freelance Software Engineer',
            'company': 'Self-Employed / Remote',
            'duration': 'Jan 2023 - Present',
            'highlights': [
                'Delivered end-to-end web and mobile products from planning to launch.',
                'Provided architecture and stack guidance for client projects.',
                'Built e-commerce, booking, and business tools with modern frameworks.',
            ],
        },
        {
            'role': 'Software Engineer',
            'company': 'Vivan Web Solution Pvt Ltd',
            'duration': 'Jan 2018 - Dec 2022',
            'highlights': [
                'Led SDLC delivery for enterprise-grade applications.',
                'Improved performance by refactoring legacy systems and optimizing database design.',
                'Collaborated with stakeholders through Agile planning and sprint execution.',
            ],
        },
    ]

    services = [
        'Custom Web Development',
        'Mobile App Development (Flutter)',
        'API Integration and Backend Engineering',
        'Python API and SaaS Development',
        'Automation, Maintenance, and Optimization',
    ]

    projects = [
        {
            'title': 'National Sports Id',
            'description': 'Platform for leagues, teams, player verification, document workflows, and payment integration.',
            'stack': 'PHP, MySQL',
        },
        {
            'title': 'MobileMoxie',
            'description': 'Contributed to a mobile SEO and ASO product with dynamic interfaces and backend services.',
            'stack': 'React.js, Symfony, PHP, MySQL',
        },
        {
            'title': 'B2B Banking Portal',
            'description': 'Enterprise admin panel for banking workflows and financial visualization.',
            'stack': 'Vue.js, Laravel, Chart.js',
        },
        {
            'title': 'FastAPI SaaS Platform',
            'description': 'Multi-tenant SaaS with async APIs, Stripe subscriptions, RBAC, and background workflows.',
            'stack': 'Python, FastAPI, PostgreSQL, Stripe, Celery',
        },
        {
            'title': 'Django Automation Suite',
            'description': 'Automation suite for scraping, data pipelines, scheduled reporting, and API integrations.',
            'stack': 'Python, Django, DRF, Celery, MySQL, Scrapy',
        },
        {
            'title': 'Capexplan',
            'description': 'Capital expenditure planning platform with approval workflows and budget tracking.',
            'stack': 'Symfony, React.js, JavaScript',
        },
    ]

    education = [
        {
            'degree': 'Bachelor of Computer Application',
            'school': 'Sardar Patel University',
            'year': '2021',
            'detail': 'CGPA: 9.42 (Grade A)',
        },
        {
            'degree': 'Higher Secondary (12th)',
            'school': 'Madhavlal Shah High School',
            'year': '2018',
            'detail': '68% (Grade B)',
        },
    ]

    skills = [
        'Python', 'FastAPI', 'Django', 'Laravel', 'Symfony', 'Flutter', 'React.js', 'Vue.js',
        'MySQL', 'PostgreSQL', 'MongoDB', 'AWS', 'Stripe', 'Docker', 'Celery', 'Git',
    ]

    pricing = {
        'hourly': '$16 / hour',
        'project_based': 'As per requirements',
        'communication': 'Basecamp, Zoom, Skype, Google Meet, Phone, Chat',
        'tracking': 'Google Sheets, Basecamp, Jira, GitHub, Daily Reports',
    }

    contact_details = {
        'email': 'saribmalek625@gmail.com',
        'phone': '+91 99097 86552',
        'location': 'Kadival, Laldarvaja Khambhat, India',
        'linkedin': 'https://www.linkedin.com/',
        'upwork': 'https://www.upwork.com/',
    }

    form = ContactForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        sender_name = form.cleaned_data['name']
        sender_email = form.cleaned_data['email']
        subject = form.cleaned_data['subject']
        message = form.cleaned_data['message']

        email_subject = f'Portfolio Contact: {subject}'
        email_body = (
            f'Name: {sender_name}\n'
            f'Email: {sender_email}\n\n'
            f'Message:\n{message}'
        )

        send_mail(
            email_subject,
            email_body,
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_RECEIVER_EMAIL],
            fail_silently=False,
            reply_to=[sender_email],
        )

        messages.success(request, 'Thank you. Your message has been sent successfully.')
        return redirect('home')

    return render(
        request,
        'portfolio/home.html',
        {
            'hero': hero,
            'experiences': experiences,
            'services': services,
            'projects': projects,
            'education': education,
            'skills': skills,
            'pricing': pricing,
            'contact_details': contact_details,
            'form': form,
        },
    )
