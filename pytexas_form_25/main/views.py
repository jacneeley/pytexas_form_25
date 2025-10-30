from django.shortcuts import render
from django.http import HttpResponse, HttpRequest,HttpResponseRedirect
from .models import UserResponse
from .forms import FormResponse

def index(request: HttpRequest):
    if request.session.get('form_submitted'):
        return HttpResponseRedirect("/thanks")

    if request.method == "POST":
        form = FormResponse(request.POST)
        if form.is_valid():
            fn = form.cleaned_data['f_name']
            ln = form.cleaned_data['l_name']
            email = form.cleaned_data['email']
            question_a = form.cleaned_data['question_a']
            UserResponse(f_name=fn, l_name=ln, email=email, question_a=question_a).save()
            
            request.session['form_submitted'] = True
            return HttpResponseRedirect("/thanks")

        request.session['form_errors'] = form.errors.get_json_data()
        return HttpResponseRedirect("/error")
    
    else:
        form = FormResponse()

    return render(request, "main/survey.html", {"form": form})

def success(request: HttpRequest):
    if not request.session.get('form_submitted', False):
        return HttpResponseRedirect("/")
    
    return render(request, "main/thanks.html", {})

def fail(request: HttpRequest):
    """not likely to happen. this is for catastrophic issues"""
    errors = request.session.get('form_errors', {})
    
    if 'form_errors' in request.session:
        del request.session['form_errors']
    
    return render(request, "main/error.html", {"errors": errors})