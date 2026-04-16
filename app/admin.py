from django.contrib import admin
from .models import Service
admin.site.register(Service)

from .models import Product
admin.site.register(Product)

from .models import Branch
admin.site.register(Branch)

from .models import Order
admin.site.register(Order)