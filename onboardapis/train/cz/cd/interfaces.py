from __future__ import annotations

import logging

from functools import lru_cache
from json import JSONDecodeError

from restfly.errors import NotFoundError

from .schema import CdObpInfoSchema, CdObpConnectivitySchema, CdObpRealtimeSchema, CdObpCurrentSchema
from ....data import store, ThreadedRestAPI

logger = logging.getLogger(__name__)


class OnBoardPortalAPI(ThreadedRestAPI):
    # noinspection HttpUrlsUsage
    API_URL = 'http://cdwifi.cz/portal/api'

    @store('info')
    def info(self) -> CdObpInfoSchema | None:
        try:
            return self.get('/vehicle/info').json()
        except (JSONDecodeError, NotFoundError):
            return None

    @store('user')
    def user(self) -> CdObpInfoSchema | None:
        try:
            return self.get('/vehicle/gateway/user').json()
        except (JSONDecodeError, NotFoundError):
            return None

    @store('connectivity')
    def connectivity(self) -> CdObpConnectivitySchema | None:
        try:
            return self.get('/vehicle/gateway/connectivity').json()
        except (JSONDecodeError, NotFoundError):
            return None

    @store('realtime')
    def realtime(self) -> CdObpRealtimeSchema | None:
        try:
            return self.get('/vehicle/realtime').json()
        except (JSONDecodeError, NotFoundError):
            return None

    @store('current')
    def current(self) -> CdObpCurrentSchema | None:
        try:
            return self.get('/timetable/connexion/current').json()
        except (JSONDecodeError, NotFoundError):
            return None

    @store('line')
    def line(self) -> dict | None:
        try:
            return self.get('/timetable/route/line').json()
        except (JSONDecodeError, NotFoundError):
            return None

    @store('advertisement_type')
    @lru_cache
    def advertisement_type(self) -> dict | None:
        try:
            return self.get('/advertisement/type').json()
        except (JSONDecodeError, NotFoundError):
            return None

    def refresh(self) -> None:
        self.current()
        self.info()
        self.realtime()
