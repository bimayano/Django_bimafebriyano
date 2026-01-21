from django.db import models


class Mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    no_hp = models.CharField(max_length=15, default='')
    alamat = models.TextField(default='')
    jurusan = models.CharField(max_length=100, default='')

    def __str__(self):
        return f"{self.nama} ({self.npm})"


class Dosen(models.Model):
    nama = models.CharField(max_length=100)
    nidn = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    no_hp = models.CharField(max_length=15)
    alamat = models.TextField()
    homebase = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nama} ({self.nidn})"


class MataKuliah(models.Model):
    nama_mk = models.CharField(max_length=100)
    kode_mk = models.CharField(max_length=10, unique=True)
    sks = models.IntegerField()
    semester = models.IntegerField()

    mhs_mk = models.ForeignKey(
        Mahasiswa,
        on_delete=models.CASCADE
    )

    dosen_mk = models.ForeignKey(
        Dosen,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.nama_mk} - {self.kode_mk}"

