from django.db import models
from django.template.defaultfilters import truncatechars
from django.utils.html import mark_safe

# Create your models here.

class GenderCategory(models.Model):
	category = models.CharField(max_length=200)

	def __str__(self):
		#return f"{self.id},{self.category}"
		return f"{self.category}"

	class Meta:
		verbose_name_plural = "1. Gender Category"


class AgeCategory(models.Model):
	category = models.CharField(max_length=200)

	def __str__(self):
		#return f"{self.id},{self.category}"
		return f"{self.category}"

	class Meta:
		verbose_name_plural = "2. Age Category"

class DiseaseCategory(models.Model):
	category = models.CharField(max_length=200)

	def __str__(self):
		#return f"{self.id},{self.category}"
		return f"{self.category}"

	class Meta:
		verbose_name_plural = "3. Disease Category"

class Profile(models.Model):	
	patient_name = models.CharField(max_length=20)
	patient_age = models.ForeignKey(AgeCategory, default=1, verbose_name="Age", on_delete=models.SET_DEFAULT, blank=True, null=True)	
	patient_sex = models.ForeignKey(GenderCategory, default=1, verbose_name="Gender", on_delete=models.SET_DEFAULT, blank=True, null=True)
	patient_character = models.TextField()	
	

	def __str__(self):
		return f"{self.id}, {self.patient_name}, {self.patient_sex}, {self.patient_age}"    

class ClinicalSituation(models.Model):	
	patient_age_target = models.ManyToManyField(AgeCategory)
	patient_sex_target = models.ManyToManyField(GenderCategory)
	patient_disease_target = models.ManyToManyField(DiseaseCategory)
	clinical_situation = models.TextField()

	@property
	def short_description(self):
		return truncatechars(mark_safe(self.clinical_situation), 200)

	def __str__(self):
		return f"{self.id}"

class Complaint(models.Model):	
	patient_age_target = models.ManyToManyField(AgeCategory)
	patient_sex_target = models.ManyToManyField(GenderCategory)
	patient_disease_target = models.ManyToManyField(DiseaseCategory)
	complaints = models.TextField()
	@property
	def short_description(self):
		return truncatechars(mark_safe(self.complaints), 100)

	def __str__(self):
		return f"{self.id}"

class MedicationExperience(models.Model):	
	patient_age_target = models.ManyToManyField(AgeCategory)
	patient_sex_target = models.ManyToManyField(GenderCategory)
	patient_disease_target = models.ManyToManyField(DiseaseCategory)
	medication_exp = models.TextField()
	@property
	def short_description(self):
		return truncatechars(mark_safe(self.medication_exp), 100)

	def __str__(self):
		return f"{self.id}"

class Other(models.Model):	
	patient_age_target = models.ManyToManyField(AgeCategory)
	patient_sex_target = models.ManyToManyField(GenderCategory)
	patient_disease_target = models.ManyToManyField(DiseaseCategory)
	others = models.TextField()
	@property
	def short_description(self):
		return truncatechars(self.others, 100)
	
	def __str__(self):
		return f"{self.id}"