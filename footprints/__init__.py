# free signals: https://194-242-56-10.sslip.io/m/gh
# This will make sure the app is always imported when
# Django starts so that shared_task will use this app.
from footprints.celery import app as celery_app

__all__ = ('celery_app',)
