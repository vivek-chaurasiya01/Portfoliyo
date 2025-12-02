from django.shortcuts import render
from contact.models import Contact  # import your model

def home(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            subject=subject,
            message=message
        )

        return render(request, 'index.html', {'success': 'Your message has been sent successfully!'})

    return render(request, 'index.html')
