from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from .utils import compress_image
from django_ckeditor_5.fields import CKEditor5Field

class Service(models.Model):

    ICON_CHOICES = [
        ('building-columns', 'Civil & Structural Construction'),
        ('road', 'Infrastructure Development'),
        ('city', 'Commercial Building Construction'),
        ('industry', 'Industrial Construction'),
        ('building-user', 'Residential Construction'),
        ('landmark', 'Government & Public Sector Projects'),
        ('drafting-compass', 'Design & Engineering Support'),
        ('diagram-project', 'Project Management & EPC'),
        ('screwdriver-wrench', 'Renovation & Retrofitting'),
        ('key', 'Turnkey Construction'),
        ('leaf', 'Sustainable & Green Construction'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.TextField(
        help_text="2–3 line summary shown in service listing"
    )
    description = models.TextField(
        help_text="Full service description for detail page"
    )

    icon = models.CharField(
        max_length=50,
        choices=ICON_CHOICES,
        help_text="Font Awesome icon name (without fa-solid)"
    )

    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    
    main_image = models.ImageField(upload_to='services/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']

    def save(self, *args, **kwargs):
        if self.main_image:
            if not self.pk:
                self.main_image = compress_image(self.main_image)
            else:
                try:
                    old_instance = Service.objects.get(pk=self.pk)
                    if self.main_image != old_instance.main_image:
                        self.main_image = compress_image(self.main_image)
                except Service.DoesNotExist:
                     pass

        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('service-detail', kwargs={'slug': self.slug})

class Blog(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    author = models.CharField(max_length=100, default="Admin")
    date = models.DateField(auto_now_add=True)
    main_image = models.ImageField(upload_to='blogs/', blank=True, null=True)
    content = CKEditor5Field('Content', config_name='extends')
    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if self.main_image:
            if not self.pk:
                self.main_image = compress_image(self.main_image)
            else:
                try:
                    old_instance = Blog.objects.get(pk=self.pk)
                    if self.main_image != old_instance.main_image:
                        self.main_image = compress_image(self.main_image)
                except Blog.DoesNotExist:
                     pass

        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog-detail', kwargs={'slug': self.slug})


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('civil', 'Civil & Structural'),
        ('infrastructure', 'Infrastructure'),
        ('commercial', 'Commercial'),
        ('industrial', 'Industrial'),
        ('residential', 'Residential'),
        ('government', 'Government / PSU'),
        ('renovation', 'Renovation & Retrofitting'),
    ]

    STATUS_CHOICES = [
        ('completed', 'Completed'),
        ('ongoing', 'Ongoing'),
        ('upcoming', 'Upcoming'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='residential')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='ongoing')
    featured = models.BooleanField(default=False)
    location = models.CharField(max_length=200)
    client = models.CharField(max_length=200, blank=True)
    area = models.CharField(max_length=100, blank=True, help_text="e.g. 3500 sq.ft")
    bedrooms = models.IntegerField(default=0, blank=True)
    bathrooms = models.IntegerField(default=0, blank=True)
    
    
    main_image = models.ImageField(upload_to='projects/', blank=True, null=True)
    
    short_description = models.TextField(blank=True)
    description = models.TextField()
    
    is_active = models.BooleanField(default=True)
    date_completed = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.main_image:
            if not self.pk:
                self.main_image = compress_image(self.main_image)
            else:
                try:
                    old_instance = Project.objects.get(pk=self.pk)
                    if self.main_image != old_instance.main_image:
                        self.main_image = compress_image(self.main_image)
                except Project.DoesNotExist:
                     pass

        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('project-detail', kwargs={'slug': self.slug})


class Testimonial(models.Model):
    name = models.CharField(max_length=200)
    client_description = models.CharField(max_length=200)
    review = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Testimonial from {self.name}"

class Contact(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    place = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Enquiry from {self.full_name}"
