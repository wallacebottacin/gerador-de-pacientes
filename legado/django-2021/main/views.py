from django.shortcuts import render
from django.views.generic import View
from django.http import HttpResponse

from .models import Profile
from .models import ClinicalSituation
from .models import Complaint
from .models import MedicationExperience
from .models import Other

from .models import GenderCategory
from .models import AgeCategory
from .models import DiseaseCategory

from .forms import GenderFilterForm
from .forms import AgeFilterForm
from .forms import DiseaseFilterForm
from .forms import CreateUserForm

from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from django.http import JsonResponse
import random


# Create your views here.

def logout_request(request):
	logout(request)
	messages.info(request, "Você saiu.")
	return redirect("main:homepage")

def homepage(request):
	return render(request, "main/home.html")

def login_request(request):
	form = AuthenticationForm()
	if request.method == 'POST':
		form = AuthenticationForm(request, request.POST)
		if form.is_valid():
			username = form.cleaned_data.get('username')
			password = form.cleaned_data.get('password')

			user = authenticate(username= username, password= password)

			if user is not None:
				login(request, user)
				messages.info(request, f"Usuário {username} entrou.")
				return redirect("main:gerar")
			else:
				messages.error(request, "Usuário ou senha inválidos.")
		else:
			messages.error(request, "Usuário ou senha inválidos.")

	return render(request, "main/login.html", context={'form':form})

def register(request):
	form = CreateUserForm
	if request.method == 'POST':
		form = CreateUserForm(request.POST)
		if form.is_valid():
			user = form.save()
			username = form.cleaned_data.get('username')
			messages.success(request, f"Usuário {username} foi criado com sucesso.")
			login(request, user)
			return redirect("main:gerar")

		else:
			for msg in form.error_messages:
				print(form.error_messages[msg])

	

	return render(request, "main/register.html", context={"form": form})


@method_decorator(login_required(login_url='/entrar'), name='dispatch')
class AjaxHandlerView(View):
	form = GenderFilterForm()
	form1 = AgeFilterForm()
	form2 = DiseaseFilterForm()

	
	def get(self, request):	
		if request.is_ajax():
			buscar = []

			buscar.append( request.GET.get('id_DISEASE'))	
			buscar.append( request.GET.get('id_AGE'))
				
		
			#print(buscar)
			
			#print(DiseaseCategory.objects.get(id=buscar[0]))
			#print(AgeCategory.objects.get(id=buscar[1]))

			
			if str(AgeCategory.objects.get(id=buscar[1])) == 'QUALQUER UM':				
				if str(DiseaseCategory.objects.get(id=buscar[0])) == 'SAÚDE DO HOMEM':
					PATIENTS = Profile.objects.all().filter(patient_sex__category__contains='HOMEM')
					RANDOM_PATIENT = random.choice(PATIENTS)
					RANDOM_PATIENT_CHARACTER = RANDOM_PATIENT.patient_character					
					#print(RANDOM_PATIENT)

				elif str(DiseaseCategory.objects.get(id=buscar[0])) == 'SAÚDE DA MULHER':					
					PATIENTS = Profile.objects.all().filter(patient_sex__category__contains='MULHER')
					RANDOM_PATIENT = random.choice(PATIENTS)
					RANDOM_PATIENT_CHARACTER = RANDOM_PATIENT.patient_character	
					#print(RANDOM_PATIENT)

				elif str(DiseaseCategory.objects.get(id=buscar[0])) == 'QUALQUER UM':		
					PATIENTS = Profile.objects.all().exclude(id=buscar[0])
					RANDOM_PATIENT = random.choice(PATIENTS)
					RANDOM_PATIENT_CHARACTER = RANDOM_PATIENT.patient_character	
					#print(RANDOM_PATIENT)
				else:
					PATIENTS = Profile.objects.all()
					RANDOM_PATIENT = random.choice(PATIENTS)
					RANDOM_PATIENT_CHARACTER = RANDOM_PATIENT.patient_character	
					#print(RANDOM_PATIENT)
										


			elif str(DiseaseCategory.objects.get(id=buscar[0])) == 'SAÚDE DO HOMEM':			
				PATIENTS = Profile.objects.all().filter(patient_sex__category__contains='HOMEM', patient_age=buscar[1])
				try:
					RANDOM_PATIENT = random.choice(PATIENTS)
					RANDOM_PATIENT_CHARACTER = RANDOM_PATIENT.patient_character	
					#print(RANDOM_PATIENT)
				except IndexError:
					RANDOM_PATIENT_CHARACTER = f"Desculpe, não existem HOMENS no estágio de vida {AgeCategory.objects.get(id=buscar[1])}"
				

			elif str(DiseaseCategory.objects.get(id=buscar[0])) == 'SAÚDE DA MULHER':
				try:					
					PATIENTS = Profile.objects.all().filter(patient_sex__category__contains='MULHER', patient_age=buscar[1])	
					RANDOM_PATIENT = random.choice(PATIENTS)
					RANDOM_PATIENT_CHARACTER = RANDOM_PATIENT.patient_character	
					#print(RANDOM_PATIENT)
				except IndexError:
					RANDOM_PATIENT_CHARACTER = f"Desculpe, ainda não existe perfil de paciente MULHER no estágio de vida {AgeCategory.objects.get(id=buscar[1])}"


			else:
				try:			
					PATIENTS = Profile.objects.all().filter(patient_age=buscar[1])
					RANDOM_PATIENT = random.choice(PATIENTS)
					RANDOM_PATIENT_CHARACTER = RANDOM_PATIENT.patient_character
				except IndexError:
					RANDOM_PATIENT_CHARACTER = f"Desculpe, ainda não existe um paciente com condição clínica {DiseaseCategory.objects.get(id=buscar[0])} no estágio de vida {AgeCategory.objects.get(id=buscar[1])}"
				#print(RANDOM_PATIENT)


			
			try:
				for gender in GenderCategory.objects.all():
					if str(RANDOM_PATIENT.patient_sex) == str(gender):
						try:
							CLINICAL_SITUATIONS = ClinicalSituation.objects.all().filter(patient_disease_target=buscar[0], patient_age_target=buscar[1], patient_sex_target=gender.id)
							RANDOM_CLINICAL_SITUATION = random.choice(CLINICAL_SITUATIONS).clinical_situation
						except IndexError:
							RANDOM_CLINICAL_SITUATION = f"Desculpe, ainda não existe situação clínica que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica {DiseaseCategory.objects.get(id=buscar[0])}"

						try :
							COMPLAINTS = Complaint.objects.all().filter(patient_disease_target=buscar[0], patient_age_target=buscar[1], patient_sex_target=gender.id)
							RANDOM_COMPLAINT = random.choice(COMPLAINTS).complaints
						except IndexError:
							RANDOM_COMPLAINT = f"Desculpe, ainda não existem queixas que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica {DiseaseCategory.objects.get(id=buscar[0])}"

						try:
							MEDICAL_EXPERIENCES = MedicationExperience.objects.all().filter(patient_disease_target=buscar[0], patient_age_target=buscar[1], patient_sex_target=gender.id)
							RANDOM_MEDICAL_EXPERIENCE = random.choice(MEDICAL_EXPERIENCES).medication_exp
						except IndexError:
							RANDOM_MEDICAL_EXPERIENCE = f"Desculpe, ainda não existem experiências com a medicação que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica {DiseaseCategory.objects.get(id=buscar[0])}"

						try:
							OTHERS = Other.objects.all().filter(patient_age_target=buscar[1])
							RANDOM_OTHER = random.choice(OTHERS).others
						except IndexError:
							RANDOM_OTHER = f"Desculpe, ainda não existe outra caracteristica que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica {DiseaseCategory.objects.get(id=buscar[0])}"


					elif str(RANDOM_PATIENT.patient_sex) == str(gender):
						try:
							CLINICAL_SITUATIONS = ClinicalSituation.objects.all().filter(patient_disease_target=buscar[0], patient_age_target=buscar[1], patient_sex_target=gender.id)
							RANDOM_CLINICAL_SITUATION = random.choice(CLINICAL_SITUATIONS).clinical_situation
						except IndexError:
							RANDOM_CLINICAL_SITUATION = f"Desculpe, ainda não existe situação clínica que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica {DiseaseCategory.objects.get(id=buscar[0])}"

						try:
							COMPLAINTS = Complaint.objects.all().filter(patient_disease_target=buscar[0], patient_age_target=buscar[1], patient_sex_target=gender.id)
							RANDOM_COMPLAINT = random.choice(COMPLAINTS).complaints
						except IndexError:
							RANDOM_COMPLAINT = f"Desculpe, ainda não existem queixas que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica {DiseaseCategory.objects.get(id=buscar[0])}"

						try:
							MEDICAL_EXPERIENCES = MedicationExperience.objects.all().filter(patient_disease_target=buscar[0], patient_age_target=buscar[1], patient_sex_target=gender.id)
							RANDOM_MEDICAL_EXPERIENCE = random.choice(MEDICAL_EXPERIENCES).medication_exp
						except IndexError:
							RANDOM_MEDICAL_EXPERIENCE = f"Desculpe, ainda não existem experiências com a medicação que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica {DiseaseCategory.objects.get(id=buscar[0])}"

						try:
							OTHERS = Other.objects.all().filter(patient_age_target=buscar[1])
							RANDOM_OTHER = random.choice(OTHERS).others
						except IndexError:
							RANDOM_OTHER = f"Desculpe, ainda não existe outra caracteristica que envolve paciente do gênero {RANDOM_PATIENT.patient_sex}, no estágio de vida {AgeCategory.objects.get(id=buscar[1])} e com condição clínica{DiseaseCategory.objects.get(id=buscar[0])}"
			
			except UnboundLocalError:
				RANDOM_CLINICAL_SITUATION = ''
				RANDOM_COMPLAINT = ''
				RANDOM_MEDICAL_EXPERIENCE = ''
				RANDOM_OTHER = ''

				
			return JsonResponse({"RANDOM_PATIENT": RANDOM_PATIENT_CHARACTER, 
								"RANDOM_CLINICAL_SITUATION": RANDOM_CLINICAL_SITUATION,
								"RANDOM_COMPLAINT": RANDOM_COMPLAINT,
								"RANDOM_MEDICAL_EXPERIENCE": RANDOM_MEDICAL_EXPERIENCE,
								"RANDOM_OTHER": RANDOM_OTHER															
								}, status=200)



		return render(request=request, template_name="main/gerador.html", context={'FORM': self.form,
																				'FORM1': self.form1,
																				'FORM2': self.form2

																				})
																	
