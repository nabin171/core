from django.shortcuts import render, redirect
from .forms import ReceipeForm

def receipes(request):
    if request.method == 'POST':
        form = ReceipeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()  # saves to the database
            return redirect(request.path)
    else:
        form = ReceipeForm()

    return render(request, 'receipes.html', {'form': form})