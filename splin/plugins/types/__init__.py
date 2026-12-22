from splin.plugins.types import (
    apply_type_alias,
    apply_type_parameters,
    apply_union_operator,
)

name = 'types'

rules = {
    'apply-union-operator': apply_union_operator,
    'apply-type-parameters': apply_type_parameters,
    'apply-type-alias': apply_type_alias,
}
