import json
import base64
from io import BytesIO
import qrcode
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST

def index(request):
    """
    Renders the QR Code Generator home/index page.
    """
    return render(request, 'qrgenerator/index.html')

@require_POST
def generate_qr(request):
    """
    Stateless API view to generate a QR Code from text/URL.
    Accepts application/json or application/x-www-form-urlencoded POST data.
    """
    try:
        # Determine format of the POST request and retrieve input
        if request.content_type == 'application/json':
            data = json.loads(request.body)
            text = data.get('text', '')
        else:
            text = request.POST.get('text', '')

        # Basic input validation
        text = text.strip()
        if not text:
            return JsonResponse({'error': 'Please enter some text or a URL.'}, status=400)

        # Generate QR code configuration
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_M,  # Medium correction is a standard default
            box_size=10,
            border=4,
        )
        qr.add_data(text)
        qr.make(fit=True)

        # Make the image using Pillow representation under-the-hood
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image to a memory stream
        buffer = BytesIO()
        img.save(buffer, format="PNG")
        img_bytes = buffer.getvalue()

        # Convert image to Base64 encoded string
        img_base64 = base64.b64encode(img_bytes).decode('utf-8')
        qr_data_url = f"data:image/png;base64,{img_base64}"

        return JsonResponse({
            'success': True,
            'qr_code': qr_data_url,
            'text': text
        })
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON format.'}, status=400)
    except Exception as e:
        return JsonResponse({'error': f'An unexpected error occurred: {str(e)}'}, status=500)
