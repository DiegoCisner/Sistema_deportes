from django.db import models

class Pais(models.Model):
    paisID = models.AutoField(primary_key=True)
    nombreais = models.CharField(max_length=100)

    class Meta:
        db_table = 'pais'

    def __str__(self):
        return self.nombreais



class Disciplina(models.Model):
    disciplinaID = models.AutoField(primary_key=True)
    nombredisciplina = models.CharField(max_length=100)

    class Meta:
        db_table = 'disciplina'

    def __str__(self):
        return self.nombredisciplina


class Deportista(models.Model):
    deportistaID = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=150)
    pais = models.CharField(max_length=100)
    disciplina = models.CharField(max_length=100)
    fechaNacimiento = models.DateField()
    estatura_cm = models.IntegerField()
    peso_kg = models.IntegerField()

    class Meta:
        db_table = 'deportista'

    def __str__(self):
        return self.nombre
