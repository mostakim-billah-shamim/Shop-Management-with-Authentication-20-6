from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import *


#----------------------Dashboard Section --------------------------

def dashboardPage(request):
    data= ProductModel.objects.all()
    cont={'data': data}
    return render(request,'pages/dashboard.html',cont)


#----------------------Authentication Section --------------------------

def RegPage(request):
    if request.method == 'POST':
        user_type = request.POST.get('user_type')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        con_password = request.POST.get('con_password')

        user_exist = UserModel.objects.filter(username=username)
        email_exist = UserModel.objects.filter(email=email)
        if user_exist or email_exist:
            return redirect('login')
        else:
            if password == con_password:
                UserModel.objects.create_user(
                    user_type=user_type,
                    username=username,
                    email=email,
                    password=password
                )
                return redirect('login')
    return render(request, 'auth/registration.html')



def LoginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request, 'auth/login.html')


def LogoutPage(request):
    logout(request)
    return redirect('dashboard')


#--------------------------------Product Section --------------------------


@login_required
def addCategoryPage(request):
    if request.method == 'POST':
        name= request.POST.get('name')
        
        cate_exist = CategoryModel.objects.filter(name__iexact=name)
        if cate_exist:
            return redirect('addProduct')
        else:
            CategoryModel.objects.create(
                name=name,
            )
            return redirect('addCategory')
    return render(request, 'pages/addCategory.html')



@login_required
def addProductPage(request):
    data= CategoryModel.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        ProductModel.objects.create(
            name=name,
            category_id=category,
            price=price,
            description=description,
            image=image
        )
        return redirect('dashboard')
    cont={'data': data}
    return render(request, 'pages/addProduct.html', cont)





@login_required
def ProductEditPage(request,id):
    data= ProductModel.objects.get(id=id)
    if request.method == 'POST':
        data.name = request.POST.get('name')        
        data.price = request.POST.get('price')
        data.description = request.POST.get('description')        

        if request.POST.get('category'):
            data.category_id = request.POST.get('category')
        if request.FILES.get('image'):
            data.image = request.FILES.get('image')
        data.save()
        return redirect('dashboard')
    cdata = CategoryModel.objects.all()
    cont={'data':data, 'cdata': cdata}
    return render(request, 'pages/editproduct.html', cont)


def ProductDeletePage(request,id):
    ProductModel.objects.get(id=id).delete()
    return redirect('dashboard')



# -----------------ORder Section--------------------
@login_required
def viewProductPage(request,id):
    pdata = ProductModel.objects.get(id=id)
    if request.method == "POST":
        quantity = int(request.POST.get('quantity'))
        
        total= pdata.price*quantity

        OrderModel.objects.create(
            user=request.user,
            product=pdata,
            quantity=quantity,
            status='pending',
            total=total
        )
        return redirect('orderlist')
    cont={'data':pdata}
    return render(request, 'pages/viewProduct.html', cont)

@login_required
def OrderlistPage(request):
    Odata = OrderModel.objects.filter(user=request.user)
    cont={'data': Odata}
    return render(request, 'pages/orderlist.html', cont)



def OrderDeletePage(request,id):
    OrderModel.objects.get(id=id).delete()
    return redirect('orderlist')


# Create your views here.
