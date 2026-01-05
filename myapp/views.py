from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Service, Blog, Project, Testimonial, Contact
from .forms import ContactForm
import urllib.request
import urllib.parse
import json

# Create your views here.
def home(request):
    featured_projects = Project.objects.filter(
        is_active=True,
        featured=True
    ).order_by('-created_at')[:5]

    testimonials = Testimonial.objects.filter(is_active=True)

    blogs = Blog.objects.filter(is_active=True).order_by('-date')[:3]

    return render(request, 'home.html', {
        'featured_projects': featured_projects,
        'blogs': blogs,
        'testimonials': testimonials,
    })


def about(request):

    testimonials = Testimonial.objects.filter(is_active=True)
    return render(request, 'about.html', {'testimonials': testimonials})

def blogs(request):
    blogs_list = Blog.objects.filter(is_active=True).order_by('-date')
    paginator = Paginator(blogs_list, 4) # 4 blogs per page
    page = request.GET.get('page')
    try:
        blogs = paginator.page(page)
    except PageNotAnInteger:
        blogs = paginator.page(1)
    except EmptyPage:
        blogs = paginator.page(paginator.num_pages)
    return render(request, 'blogs.html', {'blogs': blogs})

def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug, is_active=True)
    recent_blogs = Blog.objects.filter(is_active=True).exclude(id=blog.id).order_by('-date')[:3]
    return render(request, 'blog-detail.html', {'blog': blog, 'recent_blogs': recent_blogs})

def services(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'services.html', {'services': services})

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, is_active=True)
    services = Service.objects.filter(is_active=True)

    return render(request, 'service_detail.html', {
        'service': service,
        'services': services,
    })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            
            # Web3Forms Notification
            try:
                data = {
                    'access_key': '041c4945-46b5-474e-99b0-756e5fb26a2c',
                    'name': form.cleaned_data['full_name'],
                    'email': form.cleaned_data['email'],
                    'message': form.cleaned_data['message'],
                    'phone': form.cleaned_data['phone'],
                    'place': form.cleaned_data['place'],
                    'subject': f"New Enquiry from {form.cleaned_data['full_name']}"
                }
                
                # Send request
                data_encoded = urllib.parse.urlencode(data).encode()
                req = urllib.request.Request("https://api.web3forms.com/submit", data=data_encoded)
                urllib.request.urlopen(req)
                
            except Exception as e:
                print(f"Web3Forms Error: {e}") # Log error but don't stop flow

            messages.success(request, 'Your message has been sent successfully!')
            return redirect('contact')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', {'form': form})

def projects(request):
    category = request.GET.get('category', 'all')

    projects_list = Project.objects.filter(is_active=True)

    if category != 'all':
        projects_list = projects_list.filter(category=category)

    # Better ordering: ongoing first, then completed, then newest
    projects_list = projects_list.order_by(
        '-featured',
        '-created_at'
    )

    paginator = Paginator(projects_list, 6)
    page_number = request.GET.get('page')
    projects_page = paginator.get_page(page_number)

    return render(request, 'portfolio.html', {
        'projects': projects_page,
        'current_category': category,
    })

def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_active=True)

    other_projects = (
        Project.objects
        .filter(is_active=True)
        .exclude(id=project.id)
        .order_by('-featured', '-created_at')[:3]
    )

    return render(request, 'project-detail.html', {
        'project': project,
        'other_projects': other_projects,
    }) # Reload check

def faq(request):
    return render(request, 'faq.html')

def privacy_policy(request):
    return render(request, 'privacy-policy.html')

