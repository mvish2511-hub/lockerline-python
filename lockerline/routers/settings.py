from fastapi import APIRouter
from sqlalchemy import text

from ..schemas import HealthOut, SettingsOut
from . import SessionDep, SettingsDep


router = APIRouter(tags=["settings"])

# Supported locker sizes
SIZES = ("S", "M", "L")


@router.get(
    "/settings",
    response_model=SettingsOut,
    summary="The rules in force (read-only)"
)
def get_settings_(settings: SettingsDep) -> SettingsOut:
    return SettingsOut(
        free_window_hours=settings.free_window_hours,
        sizes=list(SIZES)
    )


@router.get(
    "/healthz",
    response_model=HealthOut,
    summary="The process is up and can reach its database"
)
def health(session: SessionDep) -> HealthOut:
    session.execute(text("SELECT 1"))
    return HealthOut(status="ok")
