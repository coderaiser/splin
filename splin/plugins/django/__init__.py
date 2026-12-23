from splin.plugins.django import (
    apply_admins_strings,
    apply_aggregates,
    apply_boolean_field,
    apply_condition,
    apply_gettext,
    apply_mail_keywords,
    apply_re_path,
    apply_savepoint_create,
)

name = 'django'
library = 'django'
anywhere = ('apply-admins-strings',)

rules = {
    'apply-re-path': apply_re_path,
    'apply-gettext': apply_gettext,
    'apply-boolean-field': apply_boolean_field,
    'apply-condition': apply_condition,
    'apply-mail-keywords': apply_mail_keywords,
    'apply-admins-strings': apply_admins_strings,
    'apply-aggregates': apply_aggregates,
    'apply-savepoint-create': apply_savepoint_create,
}
