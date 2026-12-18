from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator, FileExtensionValidator
from django.conf import settings

from .validators import validate_future_date, file_size_max_2mb

# Create your models here.

class Event(models.Model):
    title = models.CharField("título", max_length=100, validators=[MinLengthValidator(5)])
    date = models.DateField("data", validators=[validate_future_date])
    capacity = models.PositiveIntegerField("capacidade", validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField("online", default=False)
    link = models.URLField("link", blank=True)
    banner = models.ImageField("baner", upload_to='baners/', validators=[FileExtensionValidator(['jpg', 'jpeg', 'png']), file_size_max_2mb], blank=True, null=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, blank=True, null=True, on_delete=models.CASCADE)

class Ticket(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='tickets')
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])