# free signals: https://194-242-56-10.sslip.io/m/gh
# flake8: noqa
from footprints.settings_shared import *

try:
    from footprints.local_settings import *
except ImportError:
    pass
