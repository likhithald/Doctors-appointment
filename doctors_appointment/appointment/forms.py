from django import forms
from .models import Doctor, Patient, Appointment

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['name', 'specialization', 'profile']

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'age', 'gender']

class AppointmentForm(forms.ModelForm):
    doctor = forms.ModelChoiceField(queryset=Doctor.objects.all(), label="Doctor")

    class Meta:
        model = Appointment
        fields = ['doctor', 'patient', 'date', 'time', 'reason', 'status']
