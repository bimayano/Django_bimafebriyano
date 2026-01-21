from django.urls import path
from . import views

app_name = 'mahasiswa'

urlpatterns = [
    # Mahasiswa
    path('input/', views.input_mahasiswa, name='input_mahasiswa'),
    path('edit/<int:pk>/', views.edit_mahasiswa, name='edit_mahasiswa'),
    path('delete/<int:pk>/', views.delete_mahasiswa, name='delete_mahasiswa'),

    # Dosen
    path('dosen/input/', views.input_dosen, name='input_dosen'),
    path('dosen/edit/<int:pk>/', views.edit_dosen, name='edit_dosen'),
    path('dosen/delete/<int:pk>/', views.delete_dosen, name='delete_dosen'),

    # Mata Kuliah
    path('matakuliah/input/', views.input_matakuliah, name='input_matakuliah'),
    path('matakuliah/edit/<int:pk>/', views.edit_matakuliah, name='edit_matakuliah'),
    path('matakuliah/delete/<int:pk>/', views.delete_matakuliah, name='delete_matakuliah'),

    # Statistik / Grafik
    path('grafik/', views.statistik, name='grafik'),

    # Rekap pengambilan mata kuliah per mahasiswa
    path('rekap/', views.rekap_pengambilan, name='rekap_pengambilan'),
]


