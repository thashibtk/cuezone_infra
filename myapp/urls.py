from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about', views.about, name='about'),
    path('blogs', views.blogs, name='blogs'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog-detail'),
    path('services', views.services, name='services'),
    path('service/<slug:slug>/', views.service_detail, name='service-detail'),
    path('portfolio', views.projects, name='portfolio'),
    path('project/<slug:slug>/', views.project_detail, name='project-detail'),
    path('contact', views.contact, name='contact'),
    path('faq', views.faq, name='faq'),
    path('privacy-policy', views.privacy_policy, name='privacy-policy'),
]
