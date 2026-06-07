from django.shortcuts import render, redirect
from django.http import HttpResponse
from products.models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
def loginpage(request):
    if request.method=="POST":
        Username=request.POST.get("Username")
        Password=request.POST.get("Password")
        user=authenticate(request,username=Username,password=Password)
        if user:
            login(request,user)
            return redirect("home")
    return render(request,'login.html')
def signuppage(request):
    if request.method=="POST":
      Username=request.POST.get("Username")
      Email=request.POST.get("Email")
      City=request.POST.get("City")
      Password=request.POST.get("Password")
      Confirm_Password=request.POST.get("Confirm_Password")
      
      if Password==Confirm_Password:
      
       coustomerUser.objects.create_user(
          username=Username,
          email=Email,
          city=City,
          password=Confirm_Password
      )
      return redirect("login")

    return render(request,'signup.html')
@login_required
def Hmepage(request):
    return render(request,'Home.html')
@login_required
def listpage(request):
    product_data=ProductModel.objects.all()
    context={
        'product_info':product_data
    }
    return render(request,'ProductList.html',context)
@login_required
def addpage(request):
    if request.method =="POST":
        ProductModel.objects.create(
            name=request.POST.get('nname'),
            price=request.POST.get('pprice'),
            description=request.POST.get('ddescription'),
            production_date=request.POST.get('pproduction_date'),
            created_at=request.POST.get('ccreated_at'),
           product_image=request.FILES.get('pproduct_image'),

         )
        return redirect('list')
    return render(request,'AddProduct.html')
@login_required
def editpage(request,id):
     
     product_edit=ProductModel.objects.get(id=id)
     if request.method =="POST":
        product_edit.name=request.POST.get('nname')
        product_edit.description=request.POST.get('ddescription')
        product_edit.price=request.POST.get('pprice')
        product_edit.production_date=request.POST.get('pproduction_date')
        product_edit.created_at=request.POST.get('ccreated_at')
        product_edit.product_image=request.FILES.get('pproduct_image')
        product_edit.save()
        return redirect('list')
     context={
        'product_e':product_edit
     }

     return render(request,'edit.html',context)

# Create your views here.
@login_required
def deletepage(r,id):
    ProductModel.objects.get(id=id).delete()
    return redirect('list')
def logoutpage(request):
    logout(request)
    return redirect("login")
