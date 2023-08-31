from django import template  # pylint: disable=import-error

register = template.Library()  # pylint: disable=invalid-name


@register.filter(is_safe=True)
def velocloud_status_color(value: str):
    local_colors = {"CONNECTED": "success", "OFFLINE": "danger", "NEVER_ACTIVATED": "blue"}
    return local_colors.get(value, "default")

@register.filter(is_safe=True)
def velocloud_devicefound_color(value: str):
    local_colors = {"Device exists": "success", "No matching serial": "danger"}
    return local_colors.get(value, "gray")

@register.filter(is_safe=True)
def velocloud_sitefound_color(value: str):
    local_colors = {"Site exists": "success", "No matching site": "danger"}
    return local_colors.get(value, "gray")

