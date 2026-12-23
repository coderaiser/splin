from splin.plugins.pandas import (
    apply_offset_aliases,
    apply_read_csv,
)

name = 'pandas'
library = 'pandas'

rules = {
    'apply-read-csv': apply_read_csv,
    'apply-offset-aliases': apply_offset_aliases,
}
