def is_comment(path):
    if path.node.a:
        return False

    # note
    return True


def get_name(path):
    if not path.node:
        return False

    return path.node.name


def is_both(path):
    if path.node.a and path.node.b:
        return False

    return True


def is_later(path):
    if not is_next(path.node):
        return False

    return True


def is_next(a):
    return a


def is_never(path):
    if path.node:
        return False

    return False


def is_two(path, options):
    if path.node:
        return False

    return True


def is_default(path=None):
    if path.node:
        return False

    return True


@cache
def is_decorated(path):
    if path.node:
        return False

    return True


async def is_async(path):
    if path.node:
        return False

    return True


class A:
    def is_method(path):
        if path.node:
            return False

        return True


def outer():
    def is_inner(path):
        if path.node:
            return False

        return True


def is_documented(path):
    """Doc."""
    if path.node:
        return False

    return True


def is_logged(path):
    log()
    return True


def is_else(path):
    if path.node:
        return False
    else:
        pass

    return True


def is_long(path):
    if path.node:
        log()
        return False

    return True


def is_number(path):
    if path.node:
        return 1

    return True


def is_bare(path):
    if path.node:
        return False

    return


def is_unfinished(path):
    if path.node:
        return False

    pass


def is_single(path):
    return path.node.a


def is_always(path):
    return True


def is_one_call(path):
    return check(path)


def is_recursive(path):
    return is_recursive(path.parent) or isCall(path)


def is_other_root(path):
    return isName(other) or isCall(path)


def is_method_call(path):
    return path.is_ready() or isCall(path)


def is_keyword(path):
    return check(node=path) or isCall(path)


def is_two_args(path):
    return isinstance(path, ast.Name, 1) or isCall(path)


def is_builtin(node):
    return isinstance(node, str) or isCall(node)


def is_local_class(node):
    return isinstance(node, Name) or isCall(node)


def is_unknown_type(a):
    return type_of(a) in ('Name', 'Wrong')


def is_kinds(a):
    return type_of(a) in KINDS


def is_identity(path):
    if path.node is None:
        return False

    return True


def is_compared(path):
    if path.node.a == other:
        return False

    return True


def is_chained(path):
    if 1 < path.node.a < 3:
        return False

    return True


def is_ordered(path):
    return not (path.node.a > 1 and path.node.b) or isCall(path)


def is_inverted(path):
    return path.node.a and path.node.b or isCall(path) and isName(path)


def is_subscript(path):
    if path.node[name]:
        return False

    return True


def is_alias_call(path):
    node = load(path)
    return isName(node) or isCall(node)


def is_alias_element(path):
    first, *rest = path.node
    return isName(first) or isCall(first)


def is_alias_target(path):
    path.x = path.node
    return isName(path) or isCall(path)


def is_path_up(path):
    child = path.get('body')
    return isName(child.parent) or isCall(path)


def is_path_bare(path):
    child = path.get('body')
    return is_ready(child) or isCall(path)


def is_path_truthy(path):
    child = path.get('body')
    if child:
        return True

    return isCall(path)


def is_path_target(path):
    child.x = path.get('body')
    return isName(path) or isCall(path)


def is_path_star(path):
    params = path.get('params')
    one, *two = params
    return isName(one) or isCall(path)


def is_annotated(path):
    node: Node = path.node
    return isName(node) or isCall(node)


def is_loop(path):
    for item in path.node:
        pass

    return True


def is_nullish(path):
    return path.node.a + 1 or isCall(path)


def is_lambda_call(path):
    return check(lambda: 1) or isCall(path)


def is_inline(path):
    if path.node: log(); return False

    return True


def is_two_lines(path):
    if path.node:
        log(); return False

    return True


def is_nested_and(path):
    if path.node.a or (path.node.b and path.node.c):
        return True

    return False


def is_two_types(path):
    return type_of(path, 1) == 'Name' or isCall(path)


def is_keyword_call(path):
    return is_ready(node=path) or isCall(path)


def is_other_argument(path):
    return is_ready(other) or isCall(path)


def is_second_argument(path):
    return is_ready(path, 1) or isCall(path)


def is_unknown_get(path):
    child = other.get('body')
    return isName(child) or isCall(path)


def is_chain_assign(path):
    a = b = path.node
    return isName(a) or isCall(b)


def is_path_unpacked(path):
    child = path.get('body')
    a, b = child
    return isName(a) or isCall(b)


def is_unknown_unpacked(path):
    a, b = other
    return isName(a) or isCall(b)


if debug:
    pass


def is_after_if(path):
    return path.node.a


isHoisted = lambda path: path.node
pair = first = lambda path: isName(path) or isCall(path)
value = 1


if debug: is_in_suite = lambda path: isName(path) or isCall(path)

path.is_attribute = lambda path: isName(path) or isCall(path)


def is_member_call(path):
    if path.is_ready():
        return False

    return True


def is_kind_name(a):
    return type_of(a) == KIND


def is_other_method(path):
    child = path.find('body')
    return isName(child) or isCall(path)


def is_empty_get(path):
    child = path.get()
    return isName(child) or isCall(path)


def is_dynamic_get(path):
    child = path.get(name)
    return isName(child) or isCall(path)
