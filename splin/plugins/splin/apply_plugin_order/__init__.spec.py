from splin.plugins.splin import apply_plugin_order as rule
from splin.test import create_test

test = create_test(__file__, rule)


@test('splin/apply-plugin-order: report: apply_plugin_order')
def _(t):
    t.report('apply_plugin_order', 'Move utilities below the functions of the plugin')
    t.end()


@test('splin/apply-plugin-order: transform: apply_plugin_order')
def _(t):
    t.transform('apply_plugin_order')
    t.end()


@test('splin/apply-plugin-order: no report after transform: apply_plugin_order')
def _(t):
    t.no_report_after_transform('apply_plugin_order')
    t.end()


@test('splin/apply-plugin-order: no report: no_apply_plugin_order')
def _(t):
    t.no_report('no_apply_plugin_order')
    t.end()


@test('splin/apply-plugin-order: no transform: no_apply_plugin_order')
def _(t):
    t.no_transform('no_apply_plugin_order')
    t.end()
