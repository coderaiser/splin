from splin import template
from splin.operator import compare, get_binding, get_template_values, remove, replace_with
from splin.plugins.tapify._statements import expression_of

LENGTH = '__a = len(re.findall(__c, __b))'


def report():
    return "Use 't.match()' instead of 't.equal()'"


def traverse(*, push):
    def visit(path):
        variables = get_template_values(path.node, LENGTH)
        if variables is None:
            return
        name = variables['__a'].value
        following = path.get_next_sibling()
        is_checked = following and _is_checked(following.node, name)
        if is_checked and get_binding(path, name).references == 1:
            push(path)

    return {'SimpleStatementLine': visit}


def fix(path):
    variables = get_template_values(path.node, LENGTH)
    statement = template('t.match(__b, re.compile(__c))', variables, statement=True)
    remove(path.get_next_sibling())
    replace_with(path, statement.with_changes(leading_lines=path.node.leading_lines))


def _is_checked(statement, name):
    expression = expression_of(statement)
    return expression is not None and compare(expression, f't.equal({name}, 1)')
