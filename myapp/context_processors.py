from .models import Service

def services_context(request):
    """
    Make services available to all templates
    """
    return {
        'services': Service.objects.filter(is_active=True)
    }
