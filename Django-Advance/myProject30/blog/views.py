from django.core.mail import EmailMessage
from django.http import HttpResponse
from django.template.loader import render_to_string

# def send_test_email(request):
#     subject = "Welcome to My Blog"
#     message = "Thank you for subscribing to My Blog!"
#     from_email = "saif.farid09@gmail.com"
#     recipient_list = ["saif.faridi20@gmail.com"]
    
    
#     send_mail(subject, message, from_email, recipient_list)
#     return HttpResponse("Test email sent successfully!")

def send_test_email(request):
    subject = "Welcome to My Blog"
    message = render_to_string('email/welcome_mail.html', {
        'username': 'Saif',
        'course': 'Django Tutorial',
        })
    
    email = EmailMessage(
        subject,
        message,
        "saif.farid09@gmail.com",
        ["saif.faridi20@gmail.com"]
    )
    email.content_subtype = "html"  # Main content is now text/html
    email.send()
    return HttpResponse("Test email sent successfully!")
    