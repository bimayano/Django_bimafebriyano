from django.contrib import admin
from .models import Mahasiswa, Dosen, MataKuliah


@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'npm', 'email')
    search_fields = ('nama', 'npm', 'email')
    ordering = ('-id',)
    list_per_page = 25


@admin.register(Dosen)
class DosenAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'nidn', 'email', 'no_hp', 'homebase')
    search_fields = ('nama', 'nidn', 'email', 'homebase')
    list_filter = ('homebase',)
    ordering = ('nama',)
    list_per_page = 25


@admin.register(MataKuliah)
class MataKuliahAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nama_mk',
        'kode_mk',
        'sks',
        'semester',
        'dosen_mk',
        'mhs_mk'
    )
    search_fields = ('nama_mk', 'kode_mk')
    list_filter = ('semester', 'sks', 'dosen_mk')
    ordering = ('semester', 'nama_mk')
    list_per_page = 25
