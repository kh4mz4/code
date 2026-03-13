import os
import sys

from pathlib import Path
from dotenv import dotenv_values


BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.append(os.path.join(BASE_DIR, "../apps"))

ENV = dotenv_values(os.path.join(BASE_DIR, "../../.env"))


STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, os.environ.get('STATIC_PATH', '/static/'))

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, os.environ.get('MEDIA_PATH', '../../../media/'))
