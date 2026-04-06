from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpRequest
from django.template import loader
from.models import Students Member



# Create your views here.
def home(request):
	return HttpResponse("Hello django")

def test(request):
	return HttpResponse("Testing page")

def show(request):
	return HttpResponse("Now we have understand the concept of url mapping")

def abcd(request):
	return HttpResponse("ABCD wala page hai")

def Palak(request):
	return HttpResponse("Palak Kesarwani")
	
def myfirst(request):
	template=loader.get_template('myfirst.html')
	return HttpResponse(template.render())

def allmembers(request):
	template=loader.get_template('All_member.html')
	return HttpResponse(template.render())

def numbers_view(request):
	numbers=[1,2,3,4,5,"Kesarwani"]
	return render(request,"numbers.html",{"numbers":numbers})
def form(request):
    return render(request, 'form.html')

def values(request):
	mymember=Member.objects.all()
	template=loader.get_template("all_members.html")
	context={
		"my members":Member,
	}
	return HttpResponse(template.render(context,request))
