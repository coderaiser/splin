from splin.plugins.subprocess import apply_capture_output

name = 'subprocess'
library = 'subprocess'

rules = {
    'apply-capture-output': apply_capture_output,
}
