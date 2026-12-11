"""Global application settings schema."""

from app.source.settings.base import BaseAppSettings


class GlobalSettings(BaseAppSettings, env_prefix="GLOBAL_"):
    """Settings shared by application use cases."""

    DEBTORS: list[int]
