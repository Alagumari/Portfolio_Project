import json
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import (SiteSettings, Skill, Education, Experience,
                     Project, Service, Certificate, ContactMessage)
from .forms import (ContactForm, SiteSettingsForm, ProjectForm,
                    CertificateForm, SkillForm, EducationForm,
                    ExperienceForm, ServiceForm)


def get_site_settings():
    settings_obj, _ = SiteSettings.objects.get_or_create(pk=1)
    return settings_obj


# ─── Public Views ───────────────────────────────────────────────────────────

def index(request):
    site = get_site_settings()
    projects = Project.objects.filter(featured=True)[:6]
    skills = Skill.objects.all()
    services = Service.objects.all()
    education = Education.objects.all()
    experience = Experience.objects.all()
    certificates = Certificate.objects.all()
    contact_form = ContactForm()

    context = {
        'site': site,
        'projects': projects,
        'skills': skills,
        'services': services,
        'education': education,
        'experience': experience,
        'certificates': certificates,
        'contact_form': contact_form,
        'typing_texts': json.dumps(site.get_typing_texts()),
    }
    return render(request, 'portfolio/index.html', context)


def projects_view(request):
    site = get_site_settings()
    projects = Project.objects.all()
    category = request.GET.get('category', '')
    if category and category != 'all':
        projects = projects.filter(category=category)
    return render(request, 'portfolio/projects.html', {
        'site': site,
        'projects': projects,
        'selected_category': category,
    })


def projects_api(request):
    """AJAX endpoint for project filter"""
    category = request.GET.get('category', 'all')
    search = request.GET.get('search', '')
    projects = Project.objects.all()
    if category and category != 'all':
        projects = projects.filter(category=category)
    if search:
        projects = projects.filter(title__icontains=search) | \
                   projects.filter(technologies__icontains=search)
    data = []
    for p in projects:
        data.append({
            'id': p.id,
            'title': p.title,
            'description': p.description,
            'image': p.image.url if p.image else '',
            'technologies': p.get_tech_list(),
            'category': p.category,
            'github_url': p.github_url,
            'live_url': p.live_url,
            'featured': p.featured,
        })
    return JsonResponse({'projects': data})


@require_POST
def contact_submit(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        msg = form.save()
        # Try to send email
        try:
            send_mail(
                subject=f"Portfolio Contact: {msg.subject}",
                message=f"From: {msg.name} <{msg.email}>\n\n{msg.message}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=True,
            )
        except Exception:
            pass
        return JsonResponse({'success': True, 'message': 'Message sent successfully!'})
    return JsonResponse({'success': False, 'errors': form.errors})


# ─── Admin Panel Views ───────────────────────────────────────────────────────

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        messages.error(request, 'Invalid credentials or insufficient permissions.')
    return render(request, 'admin_panel/login.html')


@login_required
def admin_logout(request):
    logout(request)
    return redirect('/')


@login_required
def admin_dashboard(request):
    context = {
        'total_projects': Project.objects.count(),
        'total_messages': ContactMessage.objects.count(),
        'unread_messages': ContactMessage.objects.filter(is_read=False).count(),
        'total_certificates': Certificate.objects.count(),
        'recent_messages': ContactMessage.objects.all()[:5],
        'site': get_site_settings(),
    }
    return render(request, 'admin_panel/dashboard.html', context)


@login_required
def admin_settings(request):
    site = get_site_settings()
    if request.method == 'POST':
        form = SiteSettingsForm(request.POST, request.FILES, instance=site)
        if form.is_valid():
            form.save()
            messages.success(request, 'Settings updated successfully!')
            return redirect('admin_settings')
    else:
        form = SiteSettingsForm(instance=site)
    return render(request, 'admin_panel/settings.html', {'form': form, 'site': site})


# ─── Projects CRUD ───────────────────────────────────────────────────────────

@login_required
def admin_projects(request):
    projects = Project.objects.all()
    return render(request, 'admin_panel/projects.html', {'projects': projects})


# @login_required
# def admin_project_add(request):
#     if request.method == 'POST':
#         form = ProjectForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Project added successfully!')
#             return redirect('admin_projects')
#     else:
#         form = ProjectForm()
#     return render(request, 'admin_panel/project_form.html', {'form': form, 'action': 'Add'})
@login_required
def admin_project_add(request):
    if request.method == 'POST':
        print("POST DATA:", request.POST)  # ← இந்த line add பண்ணு
        form = ProjectForm(request.POST, request.FILES)
        print("Form valid?", form.is_valid())  # ← இதுவும்
        print("Form errors:", form.errors)     # ← இதுவும்
        if form.is_valid():
            form.save()
            messages.success(request, 'Project added successfully!')
            return redirect('admin_projects')
    else:
        form = ProjectForm()
    return render(request, 'admin_panel/project_form.html', {'form': form, 'action': 'Add'})


@login_required
def admin_project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Project updated successfully!')
            return redirect('admin_projects')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'admin_panel/project_form.html', {'form': form, 'action': 'Edit', 'project': project})


@login_required
def admin_project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted!')
        return redirect('admin_projects')
    return render(request, 'admin_panel/confirm_delete.html', {'object': project, 'type': 'Project'})


# ─── Messages ────────────────────────────────────────────────────────────────

@login_required
def admin_messages(request):
    msgs = ContactMessage.objects.all()
    return render(request, 'admin_panel/messages.html', {'messages_list': msgs})


@login_required
def admin_message_view(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    msg.is_read = True
    msg.save()
    return render(request, 'admin_panel/message_detail.html', {'msg': msg})


@login_required
def admin_message_delete(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    msg.delete()
    messages.success(request, 'Message deleted!')
    return redirect('admin_messages')


# ─── Certificates CRUD ───────────────────────────────────────────────────────

@login_required
def admin_certificates(request):
    certs = Certificate.objects.all()
    return render(request, 'admin_panel/certificates.html', {'certificates': certs})


@login_required
def admin_certificate_add(request):
    if request.method == 'POST':
        form = CertificateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Certificate added!')
            return redirect('admin_certificates')
    else:
        form = CertificateForm()
    return render(request, 'admin_panel/certificate_form.html', {'form': form, 'action': 'Add'})


@login_required
def admin_certificate_edit(request, pk):
    cert = get_object_or_404(Certificate, pk=pk)
    if request.method == 'POST':
        form = CertificateForm(request.POST, request.FILES, instance=cert)
        if form.is_valid():
            form.save()
            messages.success(request, 'Certificate updated!')
            return redirect('admin_certificates')
    else:
        form = CertificateForm(instance=cert)
    return render(request, 'admin_panel/certificate_form.html', {'form': form, 'action': 'Edit'})


@login_required
def admin_certificate_delete(request, pk):
    cert = get_object_or_404(Certificate, pk=pk)
    if request.method == 'POST':
        cert.delete()
        messages.success(request, 'Certificate deleted!')
        return redirect('admin_certificates')
    return render(request, 'admin_panel/confirm_delete.html', {'object': cert, 'type': 'Certificate'})


# ─── Skills CRUD ─────────────────────────────────────────────────────────────

@login_required
def admin_skills(request):
    skills = Skill.objects.all()
    return render(request, 'admin_panel/skills.html', {'skills': skills})


@login_required
def admin_skill_add(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Skill added!')
            return redirect('admin_skills')
    else:
        form = SkillForm()
    return render(request, 'admin_panel/skill_form.html', {'form': form, 'action': 'Add'})


@login_required
def admin_skill_edit(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, 'Skill updated!')
            return redirect('admin_skills')
    else:
        form = SkillForm(instance=skill)
    return render(request, 'admin_panel/skill_form.html', {'form': form, 'action': 'Edit'})


@login_required
def admin_skill_delete(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    skill.delete()
    messages.success(request, 'Skill deleted!')
    return redirect('admin_skills')

def about(request):
    site = get_site_settings()
    skills = Skill.objects.all()
    education = Education.objects.all()
    experience = Experience.objects.all()

    return render(request, 'portfolio/about.html', {
        'site': site,
        'skills': skills,
        'education': education,
        'experience': experience,
    })


def contact(request):
    site = get_site_settings()
    form = ContactForm()
    return render(request, 'portfolio/contact.html', {
        'site': site,
        'contact_form': form
    })

def services(request):
    site = get_site_settings()
    return render(request, 'portfolio/services.html', {
        'site': site,
        'services': Service.objects.all()
    })


def certificates(request):
    site = get_site_settings()
    return render(request, 'portfolio/certificates.html', {
        'site': site,
        'certificates': Certificate.objects.all()
    })