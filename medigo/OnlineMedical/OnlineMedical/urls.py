from django.urls import include,path
from django.conf.urls.static import static
from . import settings

urlpatterns = [
    path("medical/", include("MedicalAPP.urls")),
    path("",include("AuthAPP.urls"))
]
#urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)