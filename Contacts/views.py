from django.shortcuts import render, redirect
from .models import Contact

def home(request):
    contacts = Contact.objects.all()
    return render(request, "home.html", {"contacts": contacts})

def add_contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")

        if name and phone and email:  
            Contact.objects.create(
                name=name,
                phone=phone,
                email=email
            )
            return redirect("home")

    return render(request, "add.html")

def delete_contact(request, id):
    contact = Contact.objects.get(id=id)
    contact.delete()
    return redirect("home")

def edit_contact(request, id):
    contact = Contact.objects.get(id=id)

    if request.method == "POST":
        contact.name = request.POST.get("name")
        contact.phone = request.POST.get("phone")
        contact.email = request.POST.get("email")
        contact.save()
        return redirect("home")

    return render(request, "edit.html", {"contact": contact})

