from django.contrib import admin

# Register your models here.
from .models import Category, Product, IncomingOrder, OutgoingOrder, Cart

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(IncomingOrder)
admin.site.register(OutgoingOrder)
admin.site.register(Cart)
