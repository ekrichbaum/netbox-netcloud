from django import template  # pylint: disable=import-error

register = template.Library()  # pylint: disable=invalid-name

@register.filter(is_safe=True)
def netcloud_devicefound_color(value: str):
    local_colors = {"Device exists": "success", "No matching serial": "danger"}
    return local_colors.get(value, "gray")

@register.filter(is_safe=True)
def netcloud_devicestate_color(value: str):
    local_colors = {"online": "success", "offline": "danger"}
    return local_colors.get(value, "gray")

