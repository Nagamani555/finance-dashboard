# Finance Dashboard Backend

## Features
- CRUD operations (Create, Read, Update, Delete)
- Filters (type, category, date range)
- Role-based access (admin, analyst, viewer)
- Dashboard summary
- Simple UI

## Run
pip install fastapi uvicorn sqlalchemy  
uvicorn main:app --reload  

## URLs
- Home: http://127.0.0.1:8000/
- Docs: http://127.0.0.1:8000/docs