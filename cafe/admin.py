from django.contrib import admin

from .models import Booking

admin.site.register(Booking)

from .models import ArtActivity, CafeItem

admin.site.register(ArtActivity)
admin.site.register(CafeItem)

# Register your models here.
