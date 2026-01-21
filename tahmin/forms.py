from django import forms
from .models import EvTahmini

class EvTahminiForm(forms.ModelForm):
    class Meta:
        model = EvTahmini
        fields = ['ev_buyuklugu', 'oda_sayisi', 'bina_yasi', 'konum_puani']
        widgets = {
            'ev_buyuklugu': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ev Büyüklüğü (m²)',
                'step': '0.01',
                'min': '0'
            }),
            'oda_sayisi': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Oda Sayısı',
                'min': '1'
            }),
            'bina_yasi': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Bina Yaşı (yıl)',
                'min': '0'
            }),
            'konum_puani': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
        labels = {
            'ev_buyuklugu': 'Ev Büyüklüğü (m²)',
            'oda_sayisi': 'Oda Sayısı',
            'bina_yasi': 'Bina Yaşı (yıl)',
            'konum_puani': 'Konum Puanı (1-10)',
        }
