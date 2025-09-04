from django.db import models
from django_tenants.models import TenantMixin
from django_tenants.models import DomainMixin

class Tenant(TenantMixin):
    name=models.CharField(max_length=50)
    mail=models.CharField(max_length=50)
    domain=models.CharField(max_length=50)
    schema_name=models.CharField(max_length=25)

class Domain(DomainMixin):
    pass