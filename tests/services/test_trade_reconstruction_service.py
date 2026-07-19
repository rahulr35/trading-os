from trading_os.services.trade_reconstruction_service import TradeReconstructionService


def test_empty_execution_list_returns_empty_trade_list() -> None:
    service = TradeReconstructionService()
    trades = service.reconstruct([])
    assert trades == []
