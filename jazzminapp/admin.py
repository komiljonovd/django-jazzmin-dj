from django.contrib import admin,messages
from .models import News,Category
from django.utils.html import format_html
from django.utils import timezone
# Register your models here.


@admin.register(News,)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['image_tag','title','short_description','short_content','category','views','is_published','created_at','updated_at']
    list_display_links = ['image_tag','title','short_description','short_content','category','views','is_published','created_at','updated_at']
    exclude = ["updated_at"]
    search_fields = ['title','description','category__name','content']
    list_filter = ['is_published']
    actions = ['publish_news','hide_news']
    exclude = ['views','updated_at']
    date_hierarchy = 'created_at'

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return self.readonly_fields + ('views',)
        return super().get_readonly_fields(request, obj)

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Изображение'

    def short_content(self,obj):
        return obj.content[:10]+'...'
    short_content.short_description = 'Контент'

    def short_description(self,obj):
        return obj.description[:10]+'...'
    short_description.short_description = 'Описание'

    def is_published_display(self,obj):
        return obj.get_is_published_display()
    
    is_published_display.short_description = 'Опубликовано'



    @admin.action(description='Опубликовать новость')
    def publish_news(self, request, queryset):
        filtered = queryset.exclude(is_published=True).update(is_published=True,updated_at =timezone.now())
        return self.message_user(request, f'Опубликовано : {filtered}',level=messages.SUCCESS)

    @admin.action(description='Скрыть новость')
    def hide_news(self, request, queryset):
        filtered = queryset.exclude(is_published=False).update(is_published=False,updated_at = timezone.now())
        return self.message_user(request, f'Скрыто : {filtered}',level=messages.ERROR)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['image_tag','name','created_at','updated_at']
    list_display_links = ['image_tag','name','created_at','updated_at']
    exclude = ["updated_at"]
    search_fields = ['name']
    date_hierarchy = 'created_at'

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Изображение'