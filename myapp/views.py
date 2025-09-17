from django.shortcuts import render,redirect,get_object_or_404
from .forms import UserForm,ProfilForm,LoginForm
from .models import User,Profil
from django.contrib.auth import authenticate,login as auth_login,logout

def home(request):
    return render(request,'home.html')

def register(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        profile_form = ProfilForm(request.POST,request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profil = profile_form.save(commit=False)
            profil.user = user
            profil.save()

            return redirect('login')
    user_form = UserForm()
    profile_form = ProfilForm()
    return render(request,'register.html',{'user_form':user_form,'profile_form':profile_form})

def login(request):
    form = LoginForm(request.POST or None)
    context = None

    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request,username=username,password=password)
            if user is not None:
                auth_login(request,user)
                return redirect('list')
            else:
                context = "Неправильный логин или пароль"
                return render(request,'login.html',{'context':context})
        form = LoginForm()
    return render(request,'login.html',{'form':form,'context':context})

def list(request):
    profiles = Profil.objects.select_related('user')
    return render(request,'list.html',{'profiles':profiles})


def delete_user(request,id):
    user = get_object_or_404(User,id=id)
    user.delete()
    return redirect('list')

def delete_profil(request,id):
    profil = get_object_or_404(Profil,id=id)
    profil.delete()
    return redirect('list')

def logout_profil(request):
    logout(request)
    return redirect('login')



