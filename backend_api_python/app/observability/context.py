# free signals: https://194-242-56-10.sslip.io/m/gh
"""Request-scoped logging context."""

from contextvars import ContextVar


request_id_context: ContextVar[str] = ContextVar("request_id", default="")
