from .models import Service


def global_context(request):
    """Make services list available in every template (for footer, navbar dropdowns)."""
    return {
        'all_services': Service.objects.all(),
    }
