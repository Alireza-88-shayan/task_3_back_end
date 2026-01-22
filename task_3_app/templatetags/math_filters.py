from django import template

register = template.Library()

@register.filter
def add_float(value, arg):
    """
    Adds a float 'arg' to 'value'. Works with numbers and numeric strings.
    If conversion fails, returns the original value.
    """
    try:
        return float(value) + float(arg)
    except (ValueError, TypeError):
        return value