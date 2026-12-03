from django.contrib import admin
from .models import Category, SubCategory, ProductName, Factory, Variant, Product, StockItem, User, Order, OrderLine

admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(ProductName)
admin.site.register(Factory)
admin.site.register(Variant)
admin.site.register(Product)
admin.site.register(StockItem)
admin.site.register(User)
admin.site.register(Order)
admin.site.register(OrderLine)
