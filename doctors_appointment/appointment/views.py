from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from .models import Doctor, Patient, Appointment
from .forms import DoctorForm, AppointmentForm
from django.contrib.auth.decorators import login_required, user_passes_test
from allauth.account.views import LoginView, SignupView, LogoutView

def home(request):
    doctors = Doctor.objects.all()
    return render(request, 'appointment/home.html', {'doctors': doctors})

@login_required
def index(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointment/index.html', {'appointments': appointments})

@login_required
def new_appointment(request):
    doctors = Doctor.objects.all()  # Fetch doctors to display in dropdown
    if request.method == 'POST':
        doctor_id = request.POST.get('doctor')
        patient_name = request.POST.get('patient_name')
        patient_age = request.POST.get('patient_age')
        patient_gender = request.POST.get('patient_gender')
        date = request.POST.get('date')
        time = request.POST.get('time')
        reason = request.POST.get('reason')

        # Create a new user for the patient if needed
        patient_user = User.objects.create_user(username=patient_name, password='defaultpassword')
        
        # Create a new patient object
        patient = Patient.objects.create(user=patient_user, name=patient_name, age=patient_age, gender=patient_gender)
        
        # Get the selected doctor
        doctor = get_object_or_404(Doctor, pk=doctor_id)
        
        # Create a new appointment
        Appointment.objects.create(doctor=doctor, patient=patient, date=date, time=time, reason=reason)
        
        return redirect('index')
    
    return render(request, 'appointment/new_appointment.html', {'doctors': doctors})

def doctor_profile(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    return render(request, 'appointment/doctor_profile.html', {'doctor': doctor})

def appointment_detail(request, appointment_id):
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    return render(request, 'appointment/appointment_detail.html', {'appointment': appointment})

@login_required
def edit_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('appointment_detail', appointment_id=appointment_id)
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'appointment/edit_appointment.html', {'form': form})

@login_required
def delete_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    if request.method == 'POST':
        appointment.delete()
        return redirect('index')
    return render(request, 'appointment/confirm_delete.html', {'appointment': appointment})

# Only allow admin users to access this view
@user_passes_test(lambda u: u.is_superuser)
def manage_doctors(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = DoctorForm()
    return render(request, 'appointment/manage_doctors.html', {'form': form})

class CustomLoginView(LoginView):
    template_name = 'appointment/login.html'

class CustomSignupView(SignupView):
    template_name = 'appointment/signup.html'
