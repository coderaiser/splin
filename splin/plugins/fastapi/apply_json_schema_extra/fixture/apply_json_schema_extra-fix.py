from fastapi import Query

a = Query(None, json_schema_extra={'widget': 'select', 'order': 1}, title='A')
