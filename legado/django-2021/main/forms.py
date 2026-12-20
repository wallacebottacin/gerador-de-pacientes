from django import forms
from .models import GenderCategory
from .models import AgeCategory
from .models import DiseaseCategory
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CreateUserForm(UserCreationForm):	
	class Meta:
		model = User
		fields = ['username', 'email', 'password1', 'password2']

	def clean_email(self):
		email = self.cleaned_data.get('email')
		email_count = User.objects.filter(email=email).count()
		if email_count > 0:
			raise forms.ValidationError("This email is not valid or has already been registered.")

		return email



class GenderFilterForm(forms.Form):
	CHOICES = []
	GENDER_TUPLE = ()
	GENDERS = GenderCategory.objects.all()

	for GENDER in GENDERS:
		GENDER_TUPLE = (GENDER.id, GENDER.category)
		CHOICES.append(GENDER_TUPLE)
		

	
	GENDER = forms.ChoiceField(					
							choices=CHOICES,
							required=True
							)

class AgeFilterForm(forms.Form):
	CHOICES = []
	AGE_TUPLE = ()
	AGES = AgeCategory.objects.all()
	for AGE in AGES:
		AGE_TUPLE = (AGE.id, AGE.category)
		CHOICES.append(AGE_TUPLE)	
	
	AGE = forms.ChoiceField(
							choices=CHOICES,
							initial='1',
							required=True
							)


class DiseaseFilterForm(forms.Form):
	CHOICES = []
	DISEASE_TUPLE = ()
	DISEASES = DiseaseCategory.objects.all()
	for DISEASE in DISEASES:
		DISEASE_TUPLE = (DISEASE.id, DISEASE.category)
		CHOICES.append(DISEASE_TUPLE)	
	
	DISEASE = forms.ChoiceField(
							choices=CHOICES,
							initial='1',
							required=True
							)
    