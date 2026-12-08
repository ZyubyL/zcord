from datetime import UTC, datetime

from zcord.snowflake import Snowflake


def test_snowflake_created_at_decodes_timestamp():
    assert Snowflake(1234567890).created_at == datetime(
        2015, 1, 1, 0, 0, 0, 294000, tzinfo=UTC
    )
