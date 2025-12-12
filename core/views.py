from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Pais, Disciplina, Deportista


# ===================== LOGIN =====================

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, 'Bienvenido al sistema de deportes.')
            return redirect('home')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ===================== HOME =====================

@login_required
def home(request):
    return render(request, 'home.html', {
        'total_paises': Pais.objects.count(),
        'total_disciplinas': Disciplina.objects.count(),
        'total_deportistas': Deportista.objects.count(),
    })


# ===================== PAISES =====================

@login_required
def paises_listar(request):
    paises = Pais.objects.all().order_by('paisID')
    return render(request, 'paises/listar.html', {'paises': paises})


@login_required
def paises_crear(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombreais', '').strip()
        if not nombre:
            messages.error(request, 'El nombre es obligatorio.')
            return redirect('paises_crear')

        Pais.objects.create(nombreais=nombre)
        messages.success(request, 'País creado correctamente.')
        return redirect('paises_listar')

    return render(request, 'paises/form.html', {'titulo': 'Nuevo país'})


@login_required
def paises_editar(request, id):
    pais = Pais.objects.filter(paisID=id).first()
    if not pais:
        messages.error(request, 'El país no existe.')
        return redirect('paises_listar')

    if request.method == 'POST':
        nombre = request.POST.get('nombreais', '').strip()
        if not nombre:
            messages.error(request, 'El nombre es obligatorio.')
            return redirect('paises_editar', id=id)

        pais.nombreais = nombre
        pais.save()
        messages.success(request, 'País actualizado correctamente.')
        return redirect('paises_listar')

    return render(request, 'paises/form.html', {'titulo': 'Editar país', 'pais': pais})


@login_required
def paises_eliminar(request, id):
    pais = Pais.objects.filter(paisID=id).first()
    if not pais:
        messages.error(request, 'El país no existe.')
        return redirect('paises_listar')

    # Proteger si tiene deportistas relacionados
    if Deportista.objects.filter(pais=pais.nombreais).exists():
        messages.error(request, 'No se puede eliminar: tiene deportistas relacionados.')
        return redirect('paises_listar')

    pais.delete()
    messages.success(request, 'País eliminado correctamente.')
    return redirect('paises_listar')


# ===================== DISCIPLINAS =====================

@login_required
def disciplinas_listar(request):
    disciplinas = Disciplina.objects.all().order_by('disciplinaID')
    return render(request, 'disciplinas/listar.html', {'disciplinas': disciplinas})


@login_required
def disciplinas_crear(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombredisciplina', '').strip()
        if not nombre:
            messages.error(request, 'El nombre es obligatorio.')
            return redirect('disciplinas_crear')

        Disciplina.objects.create(nombredisciplina=nombre)
        messages.success(request, 'Disciplina creada correctamente.')
        return redirect('disciplinas_listar')

    return render(request, 'disciplinas/form.html', {'titulo': 'Nueva disciplina'})


@login_required
def disciplinas_editar(request, id):
    disciplina = Disciplina.objects.filter(disciplinaID=id).first()
    if not disciplina:
        messages.error(request, 'La disciplina no existe.')
        return redirect('disciplinas_listar')

    if request.method == 'POST':
        nombre = request.POST.get('nombredisciplina', '').strip()

        if not nombre:
            messages.error(request, 'El nombre es obligatorio.')
            return redirect('disciplinas_editar', id=id)

        disciplina.nombredisciplina = nombre
        disciplina.save()
        messages.success(request, 'Disciplina actualizada.')
        return redirect('disciplinas_listar')

    return render(request, 'disciplinas/form.html', {'titulo': 'Editar disciplina', 'disciplina': disciplina})


@login_required
def disciplinas_eliminar(request, id):
    disciplina = Disciplina.objects.filter(disciplinaID=id).first()
    if not disciplina:
        messages.error(request, 'La disciplina no existe.')
        return redirect('disciplinas_listar')

    if Deportista.objects.filter(disciplina=disciplina.nombredisciplina).exists():
        messages.error(request, 'No se puede eliminar: tiene deportistas relacionados.')
        return redirect('disciplinas_listar')

    disciplina.delete()
    messages.success(request, 'Disciplina eliminada correctamente.')
    return redirect('disciplinas_listar')


# ===================== DEPORTISTAS =====================

@login_required
def deportistas_listar(request):
    deportistas = Deportista.objects.all().order_by('deportistaID')
    return render(request, 'deportistas/listar.html', {'deportistas': deportistas})


@login_required
def deportistas_crear(request):
    paises = Pais.objects.all().order_by('nombreais')
    disciplinas = Disciplina.objects.all().order_by('nombredisciplina')

    if request.method == 'POST':
        nombre = request.POST.get('nombre').strip()
        pais = request.POST.get('pais').strip()
        discip = request.POST.get('disciplina').strip()
        fecha = request.POST.get('fechaNacimiento')
        est = request.POST.get('estatura_cm') or 0
        peso = request.POST.get('peso_kg') or 0

        if not nombre or not pais or not discip or not fecha:
            messages.error(request, 'Todos los campos son obligatorios.')
        else:
            Deportista.objects.create(
                nombre=nombre,
                pais=pais,
                disciplina=discip,
                fechaNacimiento=fecha,
                estatura_cm=est,
                peso_kg=peso
            )
            messages.success(request, 'Deportista creado correctamente.')
            return redirect('deportistas_listar')

    return render(request, 'deportistas/form.html', {
        'titulo': 'Nuevo deportista',
        'paises': paises,
        'disciplinas': disciplinas,
    })


@login_required
def deportistas_editar(request, id):
    deportista = Deportista.objects.filter(deportistaID=id).first()
    if not deportista:
        messages.error(request, 'El deportista no existe.')
        return redirect('deportistas_listar')

    paises = Pais.objects.all().order_by('nombreais')
    disciplinas = Disciplina.objects.all().order_by('nombredisciplina')

    if request.method == 'POST':
        deportista.nombre = request.POST.get('nombre').strip()
        deportista.pais = request.POST.get('pais').strip()
        deportista.disciplina = request.POST.get('disciplina').strip()
        deportista.fechaNacimiento = request.POST.get('fechaNacimiento')
        deportista.estatura_cm = request.POST.get('estatura_cm') or 0
        deportista.peso_kg = request.POST.get('peso_kg') or 0

        deportista.save()
        messages.success(request, 'Deportista actualizado correctamente.')
        return redirect('deportistas_listar')

    return render(request, 'deportistas/form.html', {
        'titulo': 'Editar deportista',
        'deportista': deportista,
        'paises': paises,
        'disciplinas': disciplinas,
    })


@login_required
def deportistas_eliminar(request, id):
    deportista = Deportista.objects.filter(deportistaID=id).first()
    if not deportista:
        messages.error(request, 'El deportista no existe.')
        return redirect('deportistas_listar')

    deportista.delete()
    messages.success(request, 'Deportista eliminado correctamente.')
    return redirect('deportistas_listar')
