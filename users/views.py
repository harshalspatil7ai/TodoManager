from django.shortcuts import render, redirect
from.forms import CustomRegistrationForm
from django.contrib import messages

def register(request):
    if request.method == "POST":
        form = CustomRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            messages.success(request, "User Created Successfully")
            return redirect("todolist")
        else:
            print(form.errors)   # 👈 DEBUG in terminal

    else:
        form = CustomRegistrationForm()

    return render(request, 'register.html', {'register_form': form})