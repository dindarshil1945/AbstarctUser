from django.shortcuts import render
from app1.models import User
from app1.forms import UserRegisterForm
from django.views import View
from django.http import HttpResponse
# Create your views here.

class UserRegisterView(View):
    def get(self,request):
        form=UserRegisterForm()
        return render(request,"register.html",{"form":form})