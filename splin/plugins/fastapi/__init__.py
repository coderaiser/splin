from splin.plugins.fastapi import (
    apply_examples,
    apply_json_schema_extra,
    apply_pattern,
)

name = 'fastapi'
library = 'fastapi'

rules = {
    'apply-pattern': apply_pattern,
    'apply-examples': apply_examples,
    'apply-json-schema-extra': apply_json_schema_extra,
}
