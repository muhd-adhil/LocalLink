from django import template

register = template.Library()


@register.filter
def stars_range(rating):
    """Return a list of booleans for star rendering. Usage: {% for filled in review.rating|stars_range %}"""
    rating = int(rating)
    return [{'filled': i < rating, 'index': i + 1} for i in range(5)]


@register.filter
def multiply(value, arg):
    """Multiply value by arg."""
    try:
        return int(value) * int(arg)
    except (ValueError, TypeError):
        return 0


@register.filter
def status_class(status):
    """Return CSS class for a booking status."""
    return f'status-badge--{status}'
