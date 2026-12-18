from django.utils import timezone
from django.core.exceptions import ValidationError

def validate_future_date(value):
    if value < timezone.now().date():
        raise ValidationError("%(value)s já passou. Escolha uma data futura", params={'value': value})
    return value

def file_size_max_2mb(value):
    if value.size > 2 * 1024 * 1024:
        raise ValidationError("tamanho do arquivo não pode exceder 2Mb.")
    return 