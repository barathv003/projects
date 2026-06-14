from django.contrib import admin
from app.models import comic,marvel_comic,games

# Register your models here.
admin.site.register(comic)
admin.site.register(marvel_comic)
admin.site.register(games)