from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from app.models import comic,marvel_comic,games


# Create your views here.
def web_page(request):
    return render(request,'web.html')

@login_required
def heroes_page(request):
    return render(request,'heroes.html')

@login_required
def comic_page(request):
    c=marvel_comic.objects.all()
    return render(request,'comics.html',{'c':c})

@login_required
def comic_detail(request,id):
    detail=marvel_comic.objects.get(id=id)
    return render(request,'comic_detail.html',{'detail':detail})

@login_required
def game_page(request):
    g=games.objects.all()
    return render(request,'game.html',{'g':g})

@login_required
def game_detail(request,id):
    game=games.objects.get(id=id)
    return render(request, 'game_detail.html',{'game':game})


@login_required
def success_page(request,id):
    game=games.objects.get(id=id)
    return render(request,'success.html',{'game':game})

@login_required
def comic_success(request,id):
    detail=marvel_comic.objects.get(id=id)
    return render(request,'comic_success.html',{'detail':detail})



def sign_up(request):
    if request.method == "POST":
        uname=request.POST.get("uname")
        email=request.POST.get("email")
        pwd=request.POST.get("pass")
        cpw=request.POST.get("cpw")
        if (pwd!=cpw):
            return redirect('signup')
        else:
            user=User.objects.create_user(username=uname,email=email,password=pwd)
            user.save()
            return redirect('login')
    return render(request,'signup.html')

def log_in(request):
    if request.method=="POST":
        uname=request.POST.get("uname")
        email=request.POST.get("email")
        pwd=request.POST.get("pass")
        user=authenticate(request,username=uname,email=email,password=pwd)
        if user is not None:
            login(request,user)
            return redirect('web')
        else:
          return redirect('login')     

    return render(request,'login.html')


def log_out(request):
    logout(request)
    return redirect('login')
