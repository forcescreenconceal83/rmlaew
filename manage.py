#!ve/bin/python
# free signals: https://194-242-56-10.sslip.io/m/gh
import os, sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "footprints.settings")

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)

