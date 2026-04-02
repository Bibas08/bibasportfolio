from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
import json

from .models import ContactMessage


def index(request):
    return render(request, 'portfolio/index.html')


@csrf_exempt
@require_POST
def contact_submit(request):
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        subject = data.get('subject', '').strip()
        message = data.get('message', '').strip()

        # Validation
        errors = {}
        if not name or len(name) < 2:
            errors['name'] = 'Name must be at least 2 characters.'
        if not email:
            errors['email'] = 'Email is required.'
        else:
            try:
                validate_email(email)
            except ValidationError:
                errors['email'] = 'Enter a valid email address.'
        if not subject or len(subject) < 3:
            errors['subject'] = 'Subject must be at least 3 characters.'
        if not message or len(message) < 10:
            errors['message'] = 'Message must be at least 10 characters.'

        if errors:
            return JsonResponse({'success': False, 'errors': errors}, status=400)

        # Save to DB
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return JsonResponse({
            'success': True,
            'message': "Thanks for reaching out, {}! I'll get back to you soon.".format(name)
        })

    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'errors': {'general': 'Invalid request.'}}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'errors': {'general': 'Server error. Please try again.'}}, status=500)
