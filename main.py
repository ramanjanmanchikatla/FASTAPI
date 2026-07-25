from fastapi import FastAPI
from router.routes import router
from router.auth import endpoints 
app = FastAPI()

app.include_router(endpoints)
app.include_router(router)
