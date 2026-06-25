from django.shortcuts import render
from .forms import loginForm

def register(request):
    if request.method == 'POST':
        form = loginForm(request.POST)

        if form.is_valid():
            return render(request, 'success.html', {
                'text': form.cleaned_data['email'],
                'pass': form.cleaned_data['password']
            })
        else:
            print(form.errors)  

    else:
        form = loginForm()

    return render(request, 'index.html', {'form': form})