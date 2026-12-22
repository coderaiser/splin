from splin.plugins.huggingface_hub import remove_useless_download_arguments as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test(
    'huggingface_hub/remove-useless-download-arguments: report: remove_useless_download_arguments'
)
def _(t):
    t.report('remove_useless_download_arguments', 'Remove removed download arguments')
    t.end()


@test(
    'huggingface_hub/remove-useless-download-arguments: transform: '
    'remove_useless_download_arguments'
)
def _(t):
    t.transform('remove_useless_download_arguments')
    t.end()


@test(
    'huggingface_hub/remove-useless-download-arguments: no report after transform: '
    'remove_useless_download_arguments'
)
def _(t):
    t.no_report_after_transform('remove_useless_download_arguments')
    t.end()


@test('huggingface_hub/remove-useless-download-arguments: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('huggingface_hub/remove-useless-download-arguments: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
