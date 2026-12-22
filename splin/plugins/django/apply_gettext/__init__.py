from splin.plugins._library import mover

include, filter, fix = mover(
    {
        ('django.utils.translation', 'ugettext'): ('django.utils.translation', 'gettext'),
        ('django.utils.translation', 'ugettext_lazy'): ('django.utils.translation', 'gettext_lazy'),
        ('django.utils.translation', 'ugettext_noop'): ('django.utils.translation', 'gettext_noop'),
        ('django.utils.translation', 'ungettext'): ('django.utils.translation', 'ngettext'),
        ('django.utils.translation', 'ungettext_lazy'): (
            'django.utils.translation',
            'ngettext_lazy',
        ),
        ('django.utils.encoding', 'force_text'): ('django.utils.encoding', 'force_str'),
        ('django.utils.encoding', 'smart_text'): ('django.utils.encoding', 'smart_str'),
    }
)


def report():
    return "Use the new names of 'gettext' and 'force_str'"
