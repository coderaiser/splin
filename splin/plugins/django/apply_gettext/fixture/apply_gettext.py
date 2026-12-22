from django.utils import translation
from django.utils.encoding import force_text
from django.utils.translation import ugettext as _, ugettext_lazy

a = ugettext_lazy('a')
b = force_text(value) + _('b')
c = translation.ungettext('a', 'b', 2)
