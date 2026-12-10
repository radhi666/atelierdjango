<<<<<<< HEAD
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Doctor, Patient, Specialty


def index(request):
    """Page d'accueil de l'application."""
    context = {
        "doctors_count": Doctor.objects.count(),
        "patients_count": Patient.objects.count(),
        "specialties_count": Specialty.objects.count(),
    }
    return render(request, "AccountApp/index.html", context)


def hello(request):
    """Exemple simple du cours : HttpResponse."""
    return HttpResponse("Bienvenue dans CabinetPlus !")


def doctor_list(request):
    doctors_list = Doctor.objects.prefetch_related("specialties").all()
    context = {"doctors_list": doctors_list}
    return render(request, "AccountApp/doctor_list.html", context)


def doctor_detail(request, doctor_id):
    doctor = get_object_or_404(
        Doctor.objects.prefetch_related("specialties"),
        pk=doctor_id,
    )
    context = {"doctor": doctor}
    return render(request, "AccountApp/doctor_detail.html", context)


def patient_list(request):
    patients_list = Patient.objects.all()
    context = {"patients_list": patients_list}
    return render(request, "AccountApp/patient_list.html", context)


def patient_detail(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    context = {"patient": patient}
    return render(request, "AccountApp/patient_detail.html", context)
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> 651d3001da0c3daf227e283cba7504ceb700be1b
