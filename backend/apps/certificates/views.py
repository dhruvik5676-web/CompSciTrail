
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404

from .models import Certificate


@login_required
def certificate_list(request):

    certificates = Certificate.objects.filter(
        student=request.user
    ).select_related(
        'course'
    ).order_by('-issued_at')

    return render(
        request,
        'certificates/certificate_list.html',
        {
            'certificates': certificates
        }
    )


@login_required
def certificate_detail(request, certificate_id):

    certificate = get_object_or_404(
        Certificate,
        certificate_id=certificate_id,
        student=request.user
    )

    return render(
        request,
        'certificates/certificate_detail.html',
        {
            'certificate': certificate
        }
    )
