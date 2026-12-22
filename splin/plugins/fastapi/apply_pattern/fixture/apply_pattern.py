from fastapi import Query
from fastapi import params

a = Query(None, regex='^a$')
b = params.Path(regex='^b$')
