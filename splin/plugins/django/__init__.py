from splin.plugins.django import (
    apply_gettext,
    apply_re_path,
)

name = 'django'

rules = {
    'apply-re-path': apply_re_path,
    'apply-gettext': apply_gettext,
}
