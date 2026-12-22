from splin.plugins.fastapi import apply_json_schema_extra as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('fastapi/apply-json-schema-extra: report: apply_json_schema_extra')
def _(t):
    t.report('apply_json_schema_extra', "Use 'json_schema_extra' instead of unknown arguments")
    t.end()


@test('fastapi/apply-json-schema-extra: transform: apply_json_schema_extra')
def _(t):
    t.transform('apply_json_schema_extra')
    t.end()


@test('fastapi/apply-json-schema-extra: no report after transform: apply_json_schema_extra')
def _(t):
    t.no_report_after_transform('apply_json_schema_extra')
    t.end()


@test('fastapi/apply-json-schema-extra: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('fastapi/apply-json-schema-extra: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
