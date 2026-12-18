from django.shortcuts import render
from model_form_app import forms


def index_view(request):
    saved = False
    if request.method == 'POST':
        emp_form_obj = forms.EMP_FORM(request.POST, request.FILES)
        if emp_form_obj.is_valid():
            emp_form_obj.save()
            saved = True
            emp_form_obj = forms.EMP_FORM()
    else:
        emp_form_obj = forms.EMP_FORM()

    return render(request, 'index.html', {'form': emp_form_obj, 'saved': saved})
