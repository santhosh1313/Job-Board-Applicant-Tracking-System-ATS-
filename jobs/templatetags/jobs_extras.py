from django import template

register = template.Library()


@register.filter
def get_item(dictionary, key):
    """Allows dict lookups by variable key inside templates: {{ mydict|get_item:key }}"""
    return dictionary.get(key, [])