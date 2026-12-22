# django

## apply-re-path

`url()` is removed in Django 4.0.

> `django.conf.urls.url()` will be removed.
>
> (c) [Django deprecation timeline](https://docs.djangoproject.com/en/6.1/internals/deprecation/)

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

## apply-gettext

The `u` aliases and `force_text` are removed in Django 4.0.

> `django.utils.encoding.force_text()` and `smart_text()` will be removed.
>
> (c) [Django deprecation timeline](https://docs.djangoproject.com/en/6.1/internals/deprecation/)

### ❌ Incorrect

```py
from django.utils import translation
from django.utils.encoding import force_text
from django.utils.translation import ugettext as _, ugettext_lazy

a = ugettext_lazy('a')
b = force_text(value) + _('b')
c = translation.ungettext('a', 'b', 2)
```

### ✅ Correct

```py
from django.utils import translation
from django.utils.encoding import force_str
from django.utils.translation import gettext as _, gettext_lazy

a = gettext_lazy('a')
b = force_str(value) + _('b')
c = translation.ngettext('a', 'b', 2)
```

## apply-boolean-field

`NullBooleanField` is removed in Django 4.0. Migrations stay.

> The model `NullBooleanField` will be removed. A stub field will remain for compatibility with historical migrations.
>
> (c) [Django deprecation timeline](https://docs.djangoproject.com/en/6.1/internals/deprecation/)

### ❌ Incorrect

```py
from django.db import models
from django.db.models import Model, NullBooleanField


class A(Model):
    a = models.NullBooleanField()
    b = NullBooleanField('B')
```

### ✅ Correct

```py
from django.db import models
from django.db.models import Model, BooleanField


class A(Model):
    a = models.BooleanField(null=True)
    b = BooleanField('B', null=True)
```

## apply-condition

`CheckConstraint(check=)` is removed in Django 6.0. Needs Django 5.1 or later.

> The `check` keyword argument of `CheckConstraint` is removed.
>
> (c) [Django 6.0 release notes](https://docs.djangoproject.com/en/6.1/releases/6.0/)

### ❌ Incorrect

```py
from django.db import models

a = models.CheckConstraint(check=models.Q(age__gte=18), name='a')
```

### ✅ Correct

```py
from django.db import models

a = models.CheckConstraint(condition=models.Q(age__gte=18), name='a')
```

## apply-mail-keywords

Optional positional mail arguments are deprecated in Django 6.0.

> `django.core.mail` APIs now require keyword arguments for less commonly used parameters. Using positional arguments for these now emits a deprecation warning
>
> (c) [Django 6.0 release notes](https://docs.djangoproject.com/en/6.1/releases/6.0/)

### ❌ Incorrect

```py
from django.core import mail
from django.core.mail import EmailMessage, send_mail

send_mail('s', 'm', 'a@b.c', to, True)
mail.mail_admins('s', 'm', True, connection)
EmailMessage('s', 'b', 'a@b.c', to, hidden)
```

### ✅ Correct

```py
from django.core import mail
from django.core.mail import EmailMessage, send_mail

send_mail('s', 'm', 'a@b.c', to, fail_silently=True)
mail.mail_admins('s', 'm', fail_silently=True, connection=connection)
EmailMessage('s', 'b', 'a@b.c', to, bcc=hidden)
```

## apply-admins-strings

Tuples in `ADMINS` and `MANAGERS` are deprecated in Django 6.0. Strings need Django 6.0 or later.

> Setting `ADMINS` or `MANAGERS` to a list of (name, address) tuples is deprecated. Set to a list of email address strings instead.
>
> (c) [Django 6.0 release notes](https://docs.djangoproject.com/en/6.1/releases/6.0/)

### ❌ Incorrect

```py
ADMINS = [('John', 'john@example.com'), ('Mary', 'mary@example.com')]
MANAGERS = [
    ('John', 'john@example.com'),
]
```

### ✅ Correct

```py
ADMINS = ['john@example.com', 'mary@example.com']
MANAGERS = [
    'john@example.com',
]
```

## apply-aggregates

The PostgreSQL aggregates are deprecated: `StringAgg` in Django 6.0, `BitAnd`, `BitOr`, `BitXor` in 6.1. Needs those versions or later.

> The PostgreSQL `StringAgg` class is deprecated in favor of the generally available `StringAgg` class.
>
> (c) [Django 6.0 release notes](https://docs.djangoproject.com/en/6.1/releases/6.0/)

See also [Django 6.1](https://docs.djangoproject.com/en/6.1/releases/6.1/).

### ❌ Incorrect

```py
from django.contrib.postgres.aggregates import ArrayAgg, BitAnd, StringAgg

a = StringAgg('name', delimiter=', ')
b = StringAgg('name', ';')
c = BitAnd('flags')
```

### ✅ Correct

```py
from django.contrib.postgres.aggregates import ArrayAgg
from django.db.models import BitAnd, StringAgg, Value

a = StringAgg('name', delimiter=Value(', '))
b = StringAgg('name', Value(';'))
c = BitAnd('flags')
```

## apply-savepoint-create

`savepoint()` is deprecated in Django 6.1. Needs Django 6.1 or later.

> `django.db.transaction.savepoint` is deprecated in favor of `savepoint_create()`.
>
> (c) [Django 6.1 release notes](https://docs.djangoproject.com/en/6.1/releases/6.1/)

### ❌ Incorrect

```py
from django.db import transaction
from django.db.transaction import savepoint

a = transaction.savepoint()
b = savepoint()
```

### ✅ Correct

```py
from django.db import transaction
from django.db.transaction import savepoint_create

a = transaction.savepoint_create()
b = savepoint_create()
```
