from academico.models import Profesor, Curso, Estudiante, Inscripcion, Perfil

prof1 = Profesor.objects.create(nombre="Ricardo", email="ricardo@skillnest.com")
prof2 = Profesor.objects.create(nombre="Cynthia", email="cynthia@skillnest.com")

curso1 = Curso.objects.create(nombre="Fundamentos de programación", descripcion="Fundamentos de programación y algoritmos", profesor=prof1)
curso2 = Curso.objects.create(nombre="Fullstack Java", descripcion="Java, POO, SpringBoot", profesor=prof2)
curso3 = Curso.objects.create(nombre="Fullstack Python", descripcion="Python, POO, Django", profesor=prof2)

est1 = Estudiante(nombre="Juanita Parra", email="juanita@losjaivas.cl")
est2 = Estudiante(nombre="Pedrito Pascal", email="pascalispunk@holi.cl")
est1.save()
est2.save()

est1 = Estudiante.objects.get(email="juanita@losjaivas.cl")
curso1 = Curso.objects.get(nombre="Fundamentos de programación")
ins1 = Inscripcion.objects.create(estudiante=est1, curso=curso1, nota_final=7.0, estado='FIN')
ins2 = Inscripcion.objects.create(estudiante=est2, curso=curso2)
ins3 = Inscripcion.objects.create(estudiante=est1, curso=curso3)

ins2 = Inscripcion.objects.get(id=3)
ins2.estado = 'FIN'
ins2.nota_final = 2
ins2.save()

Perfil.objects.create(estudiante=est1, biografia="Juanita es la baterista de los jaivas, toca música folklórica")

est2 = Estudiante.objects.get(nombre="Pedrito Pascal")

est2.delete()