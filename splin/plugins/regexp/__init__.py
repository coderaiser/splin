from splin.plugins.regexp import (
    apply_ends_with,
    apply_starts_with,
)

name = 'regexp'

rules = {
    'apply-starts-with': apply_starts_with,
    'apply-ends-with': apply_ends_with,
}
