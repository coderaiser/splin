from splin.plugins.huggingface_hub import apply_update_repo_settings as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('huggingface_hub/apply-update-repo-settings: report: apply_update_repo_settings')
def _(t):
    t.report(
        'apply_update_repo_settings',
        "Use 'update_repo_settings()' instead of 'update_repo_visibility()'",
    )
    t.end()


@test('huggingface_hub/apply-update-repo-settings: transform: apply_update_repo_settings')
def _(t):
    t.transform('apply_update_repo_settings')
    t.end()


@test(
    'huggingface_hub/apply-update-repo-settings: no report after transform: '
    'apply_update_repo_settings'
)
def _(t):
    t.no_report_after_transform('apply_update_repo_settings')
    t.end()


@test('huggingface_hub/apply-update-repo-settings: no report: clean')
def _(t):
    t.no_report('clean')
    t.end()


@test('huggingface_hub/apply-update-repo-settings: no transform: clean')
def _(t):
    t.no_transform('clean')
    t.end()
