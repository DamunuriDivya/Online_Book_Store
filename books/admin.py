from django.contrib import admin
from .models import Book, Wishlist


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'author',
        'category',
        'price',
        'discount_percentage',
        'stock'
    )

    search_fields = ('title', 'author', 'category')

    list_filter = ('category', 'discount_percentage')


admin.site.register(Wishlist)