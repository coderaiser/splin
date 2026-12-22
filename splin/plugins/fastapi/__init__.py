from splin.plugins.fastapi import (
    apply_examples,
    apply_pattern,
)

name = 'fastapi'

rules = {
    'apply-pattern': apply_pattern,
    'apply-examples': apply_examples,
}
