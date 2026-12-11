from __future__ import annotations

from collections.abc import AsyncGenerator
from typing import TYPE_CHECKING

import pytest
from examples.basic import SampleController
from litestar import Litestar

from litestar_oracledb import (
    AsyncOracleDatabaseConfig,
    AsyncOraclePoolConfig,
    OracleDatabasePlugin,
    SyncOracleDatabaseConfig,
    SyncOraclePoolConfig,
)

if TYPE_CHECKING:
    from pytest_databases.docker.oracle import OracleService


@pytest.fixture
def sync_config(oracle_service: OracleService) -> SyncOracleDatabaseConfig:
    return SyncOracleDatabaseConfig(
        pool_app_state_key="sync_db_pool",
        pool_dependency_key="sync_db_pool",
        connection_dependency_key="sync_db_connection",
        pool_config=SyncOraclePoolConfig(
            user=oracle_service.user,
            password=oracle_service.password,
            host=oracle_service.host,
            port=oracle_service.port,
            service_name=oracle_service.service_name,
        ),
    )


@pytest.fixture
def async_config(oracle_service: OracleService) -> AsyncOracleDatabaseConfig:
    return AsyncOracleDatabaseConfig(
        pool_config=AsyncOraclePoolConfig(
            user=oracle_service.user,
            password=oracle_service.password,
            host=oracle_service.host,
            port=oracle_service.port,
            service_name=oracle_service.service_name,
        ),
    )


@pytest.fixture
def plugin(
    async_config: AsyncOracleDatabaseConfig, sync_config: SyncOracleDatabaseConfig
) -> OracleDatabasePlugin[AsyncOracleDatabaseConfig | SyncOracleDatabaseConfig]:
    return OracleDatabasePlugin(config=[async_config, sync_config])


@pytest.fixture(name="app")
async def fx_app(plugin: OracleDatabasePlugin) -> AsyncGenerator[Litestar, None]:
    """App fixture.

    Returns:
        An application instance, configured via plugin.
    """

    yield Litestar(
        plugins=[plugin],
        route_handlers=[SampleController],
    )
