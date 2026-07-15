from trading_os.common.ids import new_uuid


def test_new_uuid_generates_unique_ids() -> None:
    first = new_uuid()
    second = new_uuid()

    assert first != second
