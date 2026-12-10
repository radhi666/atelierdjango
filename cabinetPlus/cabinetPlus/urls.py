<<<<<<< HEAD
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
=======
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
>>>>>>> 651d3001da0c3daf227e283cba7504ceb700be1b
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)