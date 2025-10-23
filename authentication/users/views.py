from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from django.views import View
from users.forms import SignupForm,LoginForm
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
class Home(View):
    def get(self,request):
        return render(request,'home.html')

class Register(View):
    def get(self, request):
        # form_instance = SignupForm()
        # context = {'form': form_instance}
        # return render(request, 'register.html',context)

        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)


    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            print('error')
            return redirect('userlogin')  # or any valid URL name in your project
        else:
            context = {'form': form_instance}
            return render(request, 'register.html', context)

class Userlogin(View):
    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'userlogin.html',context)

    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            username=form_instance.cleaned_data['username']
            password=form_instance.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, 'Username or Password is incorrect')
                return render(request,'userlogin.html',{'form':form_instance})


class Userlogout(View):
    def get(self,request):
        logout(request)
        return redirect('userlogin')
# Create your views here.
