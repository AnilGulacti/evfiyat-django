from django.db import models

class EvTahmini(models.Model):
    ev_buyuklugu = models.FloatField(verbose_name="Ev Büyüklüğü (m²)")
    oda_sayisi = models.IntegerField(verbose_name="Oda Sayısı")
    bina_yasi = models.IntegerField(verbose_name="Bina Yaşı (yıl)")
    konum_puani = models.IntegerField(
        verbose_name="Konum Puanı (1-10)",
        choices=[(i, str(i)) for i in range(1, 11)]
    )
    tahmini_fiyat = models.DecimalField(max_digits=12, decimal_places=2)
    olusturulma_tarihi = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Ev Tahminleri"
        ordering = ['-olusturulma_tarihi']

    def __str__(self):
        return f"{self.ev_buyuklugu}m² - ₺{self.tahmini_fiyat:,.2f}"
    
