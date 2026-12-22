from django.utils import translation
from django.utils.encoding import force_str
from django.utils.translation import gettext as _, gettext_lazy

a = gettext_lazy('a')
b = force_str(value) + _('b')
c = translation.ngettext('a', 'b', 2)
