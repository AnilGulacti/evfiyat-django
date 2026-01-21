from django.contrib import admin
from .models import EvTahmini

@admin.register(EvTahmini)
class EvTahminiAdmin(admin.ModelAdmin):
    list_display = ('ev_buyuklugu', 'oda_sayisi', 'bina_yasi', 'konum_puani', 'tahmini_fiyat', 'olusturulma_tarihi')
    list_filter = ('olusturulma_tarihi', 'oda_sayisi', 'konum_puani')
    search_fields = ('ev_buyuklugu',)
    readonly_fields = ('tahmini_fiyat', 'olusturulma_tarihi')
    fieldsets = (
        ('Ev Bilgileri', {
            'fields': ('ev_buyuklugu', 'oda_sayisi', 'bina_yasi', 'konum_puani')
        }),
        ('Sonuç', {
            'fields': ('tahmini_fiyat',)
        }),
        ('Tarih', {
            'fields': ('olusturulma_tarihi',),
            'classes': ('collapse',)
        }),
    )
