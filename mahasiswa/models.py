from django.db import models
class Mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20)
    email = models.EmailField()
    def __str__(self):
        return f"{self.nama} ({self.npm})"
