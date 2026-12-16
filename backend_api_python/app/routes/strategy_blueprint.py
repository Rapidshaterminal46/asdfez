# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Shared strategy blueprint.

Strategy routes are split across modules while preserving the same blueprint
and URL prefixes registered by `app.openapi.register`.
"""
from app.openapi.blueprint import HumanBlueprint as Blueprint


strategy_blp = Blueprint('strategy', __name__)
