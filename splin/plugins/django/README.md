# django

## apply-re-path

> `url()` is removed in Django 4.0.

See [Django deprecation timeline](https://docs.djangoproject.com/en/6.1/internals/deprecation/).

### ❌ Incorrect

```py
from django.conf.urls import include, url

urlpatterns = [
    url(r'^a/', include('a.urls')),
]
```

### ✅ Correct

```py
from django.conf.urls import include
from django.urls import re_path

urlpatterns = [
    re_path(r'^a/', include('a.urls')),
]
```
