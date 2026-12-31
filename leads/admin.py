from django.contrib import admin

# Register your models here.
from .models import Agent,Lead

admin.site.register(Agent)
admin.site.register(Lead)