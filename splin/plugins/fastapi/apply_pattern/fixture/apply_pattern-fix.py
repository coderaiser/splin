from fastapi import Query
from fastapi import params

a = Query(None, pattern='^a$')
b = params.Path(pattern='^b$')
