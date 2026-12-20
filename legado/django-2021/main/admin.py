from django.contrib import admin
from .models import Profile
from .models import ClinicalSituation
from .models import Complaint
from .models import MedicationExperience
from .models import Other
from .models import GenderCategory
from .models import AgeCategory
from .models import DiseaseCategory
from tinymce.widgets import TinyMCE
from django.db import models
# Register your models here.


class ProfileAdmin(admin.ModelAdmin):
	formfield_overrides = {
		models.TextField: {'widget': TinyMCE()}
	}

	list_display = ("id", "patient_name", "patient_sex", "patient_age")

class CaseAdmin(admin.ModelAdmin):
	formfield_overrides = {
		models.TextField: {'widget': TinyMCE()}
	}
	list_display = ["id", "short_description"]	

	#list_display = ("id", "patient_disease_target", "patient_sex_target", "patient_age_target")


admin.site.register(GenderCategory)
admin.site.register(AgeCategory)
admin.site.register(DiseaseCategory)

admin.site.register(Profile, ProfileAdmin)
admin.site.register(ClinicalSituation, CaseAdmin)
admin.site.register(Complaint, CaseAdmin)
admin.site.register(MedicationExperience, CaseAdmin)
admin.site.register(Other, CaseAdmin)
