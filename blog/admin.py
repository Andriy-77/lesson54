from django.contrib import admin
from .models import Article, Tag

def mark_as_featured(modeladmin, request, queryset):
    queryset.update(is_featured=True)
mark_as_featured.short_description = "Mark selected articles as Featured"

def reset_views(modeladmin, request, queryset):
    queryset.update(views=0)
reset_views.short_description = "Reset views counter"


class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'views', 'likes', 'is_featured', 'published_at']
    list_filter = ['is_featured', 'published_at', 'author', 'tags']
    search_fields = ['title', 'content']
    list_editable = ['is_featured']
    filter_horizontal = ['tags']  # Зручний виджет для ManyToMany*
    readonly_fields = ['views', 'likes']  # Тільки для читання*
    actions = [mark_as_featured, reset_views]


class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'color']
    search_fields = ['name']


admin.site.register(Article, ArticleAdmin)
admin.site.register(Tag, TagAdmin)

