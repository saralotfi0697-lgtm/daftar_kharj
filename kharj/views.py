from django.shortcuts import render , redirect , get_list_or_404 
from django.contrib import messages
from .models import Expense
def home(request):
    expenses=Expense.objects.all()
    return render(request,'kharj/home.html' , {'expenses':expenses , 'count':len(expenses)})

# Create your views here.
