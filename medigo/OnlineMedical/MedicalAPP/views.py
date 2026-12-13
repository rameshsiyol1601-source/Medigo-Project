from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from . forms import MedicalForm
from . models import Medical

def show_views(request):
    med_obj_qs = Medical.objects.all()
    template_name = "MedicalAPP/show.html"
    context = {'med_obj_qs':med_obj_qs}
    return render (request,template_name,context)

def add_views(request):
    form = MedicalForm()
    if request.method == "POST":
        form = MedicalForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("/medical/show/")
    template_name = "MedicalAPP/add.html"
    context = {'form':form}
    return render (request,template_name,context)


def update_views(request,i):
    med_obj = Medical.objects.get(id=i)
    form = MedicalForm(instance=med_obj)
    if request.method == "POST":
        form = MedicalForm(request.POST,instance=med_obj)
        if form.is_valid():
            form.save()
            return redirect("/medical/show/")
    template_name = "MedicalAPP/add.html"
    context = {'form':form}
    return render (request,template_name,context)



def delete_views(request,i):
    fur_obj = Medical.objects.get(id=i)
    fur_obj.delete()
    return redirect("/medical/show/")




# Create your views here.


# Create your views here.
