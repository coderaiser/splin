from splin.plugins.django import (
    apply_boolean_field,
    apply_condition,
    apply_gettext,
    apply_mail_keywords,
    apply_re_path,
)

name = 'django'

rules = {
    'apply-re-path': apply_re_path,
    'apply-gettext': apply_gettext,
    'apply-boolean-field': apply_boolean_field,
    'apply-condition': apply_condition,
    'apply-mail-keywords': apply_mail_keywords,
}
