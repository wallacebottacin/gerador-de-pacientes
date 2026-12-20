"""supervisao URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from main.views import AjaxHandlerView
from main.views import homepage
from main.views import register
from main.views import login_request
from main.views import logout_request



app_name = "main"

urlpatterns = [
    path("sair", logout_request, name="sair"),
	path("registrar", register, name="register"),
	path("entrar", login_request, name="login"),
	path("", homepage, name="homepage"),
	path("inicio", homepage, name="homepage"),
	path("gerar", AjaxHandlerView.as_view(), name="gerar"),
    
]
