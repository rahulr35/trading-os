"""Composition-root package for Trading OS.

Construction of the application object graph lives here so that entry points
(CLI, tests, scripts) never wire dependencies inline. The public entry point is
``create_container`` (see :mod:`trading_os.app.bootstrap.container`).

The ``bootstrap()`` infra-initialisation function is re-exported from
:mod:`trading_os.app.bootstrap.infra` for backwards compatibility with
existing scripts that did ``from trading_os.app.bootstrap import bootstrap``.
"""

from trading_os.app.bootstrap.infra import bootstrap

__all__ = ["bootstrap"]
