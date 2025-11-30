from django.db import models

# Create your models here.

class Kurs(models.Model):
    nomi = models.CharField(max_length=100)
    davomiyligi_oy = models.IntegerField()
    narxi = models.DecimalField(max_digits=8, decimal_places=2)
    boshlanish_sanasi = models.DateField()

    def __str__(self):
        return self.nomi

class Oqituvchi(models.Model):
    ism = models.CharField(max_length=50)
    familiya = models.CharField(max_length=50)
    mutaxassislik = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.ism} {self.familiya}"

class Oquvchi(models.Model):
    ism = models.CharField(max_length=50)
    familiya = models.CharField(max_length=50)
    kurslar = models.ManyToManyField(Kurs)
    telefon = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.ism} {self.familiya}"