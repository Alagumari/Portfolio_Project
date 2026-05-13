from django.db import models
from django.utils import timezone

class SiteSettings(models.Model):
    name = models.CharField(max_length=100, default="Your Name")
    title = models.CharField(max_length=200, default="Full Stack Developer")
    bio = models.TextField(default="A passionate developer...")
    about_text = models.TextField(default="About me details...")
    email = models.EmailField(default="your@email.com")
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100, blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    resume = models.FileField(upload_to='resume/', blank=True, null=True)
    map_embed_url = models.TextField(blank=True, default="")
    typing_texts = models.CharField(max_length=500, default="Full Stack Developer,UI/UX Designer,Python Developer")

    class Meta:
        verbose_name = "Site Settings"

    def __str__(self):
        return f"Settings - {self.name}"

    def get_typing_texts(self):
        return [t.strip() for t in self.typing_texts.split(',')]


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('tools', 'Tools & Others'),
        ('design', 'Design'),
    ]
    name = models.CharField(max_length=100)
    percentage = models.IntegerField(default=80)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='frontend')
    icon = models.CharField(max_length=50, blank=True, help_text="Font Awesome icon class e.g. fab fa-python")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} - {self.percentage}%"


class Education(models.Model):
    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    year = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['-order']

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Experience(models.Model):
    position = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    start_date = models.CharField(max_length=50)
    end_date = models.CharField(max_length=50, default="Present")
    description = models.TextField()
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['-order']

    def __str__(self):
        return f"{self.position} at {self.company}"


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web', 'Web Development'),
        ('mobile', 'Mobile App'),
        ('ml', 'Machine Learning'),
        ('design', 'UI/UX Design'),
        ('other', 'Other'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(max_length=500, help_text="Comma separated: Python, Django, React")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='web')
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['-featured', '-order', '-created_at']

    def __str__(self):
        return self.title

    def get_tech_list(self):
        return [t.strip() for t in self.technologies.split(',')]


class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, help_text="Font Awesome icon class")
    color = models.CharField(max_length=20, default="#667eea")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class Certificate(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    date = models.CharField(max_length=50)
    image = models.ImageField(upload_to='certificates/')
    credential_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['-order']

    def __str__(self):
        return f"{self.title} - {self.issuer}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    received_at = models.DateTimeField(default=timezone.now)
    is_read = models.BooleanField(default=False)
    is_replied = models.BooleanField(default=False)

    class Meta:
        ordering = ['-received_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"
