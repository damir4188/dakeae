from django.contrib import admin

from .models import CustomUser,Language,Genres,Country,Comment,Actor,Movie

admin.site.register(CustomUser)
admin.site.register(Language)
admin.site.register(Genres)
admin.site.register(Country)
admin.site.register(Comment)
admin.site.register(Actor)
admin.site.register(Movie)