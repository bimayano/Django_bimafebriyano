from django import forms
from .models import Mahasiswa, Dosen, MataKuliah

class MahasiswaForm(forms.ModelForm):
    JURUSAN_CHOICES = [
        ('', 'Pilih Jurusan'),
        ('Teknik Informatika', 'Teknik Informatika'),
        ('Sistem Informasi', 'Sistem Informasi'),
        ('Teknik Komputer', 'Teknik Komputer'),
        ('Manajemen Informatika', 'Manajemen Informatika'),
    ]
    jurusan = forms.ChoiceField(choices=JURUSAN_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = Mahasiswa
        fields = ['nama', 'npm', 'email', 'no_hp', 'alamat', 'jurusan']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
            'npm': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class DosenForm(forms.ModelForm):
    class Meta:
        model = Dosen
        fields = ['nama', 'nidn', 'email', 'no_hp', 'alamat', 'homebase']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
            'nidn': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'homebase': forms.TextInput(attrs={'class': 'form-control'}),
        }

class MataKuliahForm(forms.ModelForm):
    class Meta:
        model = MataKuliah
        fields = ['nama_mk', 'kode_mk', 'sks', 'semester', 'mhs_mk', 'dosen_mk']
        widgets = {
            'nama_mk': forms.TextInput(attrs={'class': 'form-control'}),
            'kode_mk': forms.TextInput(attrs={'class': 'form-control'}),
            'sks': forms.NumberInput(attrs={'class': 'form-control'}),
            'semester': forms.NumberInput(attrs={'class': 'form-control'}),
            'mhs_mk': forms.Select(attrs={'class': 'form-select'}),
            'dosen_mk': forms.Select(attrs={'class': 'form-select'}),
        }
