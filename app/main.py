from fastapi import FastAPI, Depends, HTTPException, status
from app.routes.vault import router as vault_router
from app.routes.transaction import router as transaction_router
from app.routes.list_assets import router as list_assets_router
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import secrets
from app.config import SWAGGER_USERNAME, SWAGGER_PASSWORD

app = FastAPI(
    title="Fireblocks API",
    version="1.0.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)
app.include_router(list_assets_router)
app.include_router(vault_router)
app.include_router(transaction_router)

security = HTTPBasic()


def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    correct_username = secrets.compare_digest(
        credentials.username, SWAGGER_USERNAME
    )
    correct_password = secrets.compare_digest(
        credentials.password, SWAGGER_PASSWORD
    )

    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )


@app.get("/openapi.json", include_in_schema=False)
def openapi(credentials: HTTPBasicCredentials = Depends(authenticate)):
    return get_openapi(
        title=app.title,
        version=app.version,
        routes=app.routes,
    )


@app.get("/docs", include_in_schema=False)
def swagger_docs(credentials: HTTPBasicCredentials = Depends(authenticate)):
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title=f"{app.title} - Swagger UI",
    )
@app.get("/")
def health():
    return {"status": "OK"}