from django.db import models

# Create your models here.
class Estudiante(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"Estudiante: {self.nombre}"
    
class Profesor(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"Estudiante: {self.nombre}"
    

class Curso(models.Model):
    profesor = models.ForeignKey(
        Profesor,
        on_delete = models.CASCADE,
        related_name = 'cursos'
    )
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    estudiantes = models.ManyToManyField(
        Estudiante,
        through = 'Inscripcion',
        related_name = 'cursos'
    )

class Perfil(models.Model):
    estudiante = models.OneToOneField(
        Estudiante,
        on_delete = models.CASCADE,
        related_name = 'perfil'
    )
    biografia = models.TextField(blank=True, null=True)
    foto = models.TextField(blank=True, null=True)
    redes = models.TextField(blank=True, null=True)

class Inscripcion(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    fecha_inscripcion = models.DateField(auto_now_add=True)
    estado = models.CharField(
        max_length = 3,
        choices = [('ACT', 'Activo'), ('FIN', 'Finalizado')],
        default = 'ACT'
    )
    nota_final = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)