from django.shortcuts import render, redirect
from .forms import PersonForm

def person_create(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = PersonForm()
    return render(request, 'person_form.html', {'form': form})

def success(request):
    return render(request, 'success.html')
