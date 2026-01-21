from django.shortcuts import render
from django.http import JsonResponse
from decimal import Decimal
from .models import EvTahmini
from .forms import EvTahminiForm

def calculate_price(ev_buyuklugu, oda_sayisi, bina_yasi, konum_puani):
    """
    Basit fiyat tahmin algoritması
    """
    # Temel fiyat (m² başına)
    taban_fiyat = Decimal('8000')  # ₺ per m²
    
    # Hesaplamalar
    fiyat = Decimal(str(ev_buyuklugu)) * taban_fiyat
    
    # Oda sayısına göre ek fiyat
    fiyat += Decimal(oda_sayisi) * Decimal('50000')
    
    # Bina yaşına göre indirim/ek fiyat
    # Eski bina = indirim, yeni bina = ek fiyat
    yas_faktoru = Decimal('1') - (Decimal(str(bina_yasi)) * Decimal('0.01'))
    yas_faktoru = max(Decimal('0.5'), min(Decimal('1.3'), yas_faktoru))  # Min 50%, Max 130%
    fiyat *= yas_faktoru
    
    # Konum puanına göre çarpan (1-10)
    konum_faktoru = Decimal(str(konum_puani)) / Decimal('5')
    konum_faktoru = max(Decimal('0.6'), min(Decimal('1.8'), konum_faktoru))
    fiyat *= konum_faktoru
    
    return round(fiyat, 2)

def index(request):
    form = EvTahminiForm()
    tahmini = None
    
    if request.method == 'POST':
        form = EvTahminiForm(request.POST)
        if form.is_valid():
            ev = form.save(commit=False)
            
            # Fiyat tahminini hesapla
            tahmini_fiyat = calculate_price(
                ev.ev_buyuklugu,
                ev.oda_sayisi,
                ev.bina_yasi,
                ev.konum_puani
            )
            
            ev.tahmini_fiyat = tahmini_fiyat
            ev.save()
            tahmini = ev
    
    context = {
        'form': form,
        'tahmini': tahmini,
    }
    return render(request, 'tahmin/index.html', context)

