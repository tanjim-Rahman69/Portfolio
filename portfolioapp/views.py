from django.shortcuts import render

def homepage(request):
	return render(request, 'portfolioapp/homepage.html')
