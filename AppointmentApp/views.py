from django.shortcuts import get_object_or_404, render

from .models import Appointment


def appointment_list(request):
    appointments_list = (
        Appointment.objects.select_related("doctor", "patient").all()
    )
    context = {"appointments_list": appointments_list}
    return render(request, "AppointmentApp/appointment_list.html", context)


def appointment_detail(request, appointment_id):
    appointment = get_object_or_404(
        Appointment.objects.select_related("doctor", "patient"),
        pk=appointment_id,
    )
    context = {"appointment": appointment}
    return render(request, "AppointmentApp/appointment_detail.html", context)
