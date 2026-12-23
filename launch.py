"""AirHomeCaster launcher: adds the repo root to sys.path then runs the GUI.

Also captures stderr to airhomecaster_error.log and pyatv protocol traces
to airhomecaster_pyatv.log for post-mortem debugging.
"""
import logging
import logging.handlers
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

ERR_LOG = os.path.join(HERE, "airhomecaster_error.log")
_err = open(ERR_LOG, "w", encoding="utf-8", buffering=1)
sys.stderr = _err
sys.excepthook = lambda *a: (_err.write(repr(a) + "\n"), _err.flush())

# pyatv protocol trace for diagnosing receiver-specific failures. DEBUG dumps
# every RTSP body synchronously from the event loop thread, so it stays off
# unless AIRHOMECASTER_DEBUG=1 is set.
_atv_log = logging.handlers.RotatingFileHandler(
    os.path.join(HERE, "airhomecaster_pyatv.log"),
    maxBytes=2_000_000, backupCount=1, encoding="utf-8")
_atv_log.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)s %(name)s: %(message)s"))
_atv = logging.getLogger("pyatv")
_atv.setLevel(
    logging.DEBUG if os.environ.get("AIRHOMECASTER_DEBUG") == "1" else logging.INFO)
_atv.addHandler(_atv_log)

import faulthandler
faulthandler.enable(_err)

from airhomecaster.app import main  # noqa: E402

if __name__ == "__main__":
    main()
