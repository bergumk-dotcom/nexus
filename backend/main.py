from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from backend.config.settings import settings
from backend.config.db import db
from backend.routes import auth
from backend.routes import dashboard
from backend.routes import market
from backend.routes import partners
from backend.routes import social
from backend.routes import risk
from backend.routes import investments
from backend.routes import notifications
from backend.routes import analytics
from backend.routes import reports

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    db.connect()
    yield
    # Shutdown
    db.close()

app = FastAPI(title="Market Intelligence Dashboard API", lifespan=lifespan)

# CORS Configuration
origins = settings.CORS_ORIGINS.split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["dashboard"])
app.include_router(market.router, prefix="/api/v1", tags=["market"])
app.include_router(partners.router, prefix="/api/v1", tags=["partners"])
app.include_router(social.router, prefix="/api/v1", tags=["social"])
app.include_router(risk.router, prefix="/api/v1", tags=["risks"])
app.include_router(investments.router, prefix="/api/v1", tags=["investments"])
app.include_router(notifications.router, prefix="/api/v1", tags=["notifications"])
app.include_router(analytics.router, prefix="/api/v1", tags=["analytics"])
app.include_router(reports.router, prefix="/api/v1", tags=["reports"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Market Intelligence Dashboard API"}

@app.get("/healthz")
async def health_check():
    try:
        # Check DB connection
        if db.client:
            await db.client.admin.command('ping')
            return {"status": "ok", "db": "connected"}
        else:
            return {"status": "error", "db": "disconnected", "detail": "Client not initialized"}
    except Exception as e:
        return {"status": "error", "db": "disconnected", "detail": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=settings.PORT, reload=True)