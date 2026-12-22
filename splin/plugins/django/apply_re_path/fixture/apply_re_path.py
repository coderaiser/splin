from django.conf.urls import include, url

urlpatterns = [
    url(r'^a/', include('a.urls')),
]
