from splin.plugins.unittest import apply_assert_equal

name = 'unittest'
library = 'unittest'
anywhere = ('apply-assert-equal',)

rules = {
    'apply-assert-equal': apply_assert_equal,
}
