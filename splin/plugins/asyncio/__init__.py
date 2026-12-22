from splin.plugins.asyncio import add_missing_async, add_missing_await, remove_useless_async

name = 'asyncio'

rules = {
    'add-missing-await': add_missing_await,
    'remove-useless-async': remove_useless_async,
    'add-missing-async': add_missing_async,
}
