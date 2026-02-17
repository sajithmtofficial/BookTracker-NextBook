from django.contrib import admin
from django.urls import path
from books.views import home, update_page, delete_book
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('update/<int:id>/', update_page, name='update_page'),
    path('delete/<int:id>/', delete_book, name='delete_book'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
