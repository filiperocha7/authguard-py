"""authguard-py: detector de anomalias em registros de login."""

from .models import Alert, LoginEvent

__all__ = ["Alert", "LoginEvent"]
__version__ = "0.1.0"
