from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Service, Blog, Project

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'monthly'

    def items(self):
        return [
            'home', 'about', 'services', 'portfolio', 
            'blogs', 'contact', 'faq', 'privacy-policy'
        ]

    def location(self, item):
        return reverse(item)

class ServiceSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Service.objects.filter(is_active=True)

class ProjectSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Project.objects.filter(is_active=True)

class BlogSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Blog.objects.filter(is_active=True)
