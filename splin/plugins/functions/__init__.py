from splin.plugins.functions import (
    apply_cache,
    remove_useless_lambda,
)

name = 'functions'

rules = {
    'apply-cache': apply_cache,
    'remove-useless-lambda': remove_useless_lambda,
}
