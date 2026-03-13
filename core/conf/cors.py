CORS_ALLOW_ALL_ORIGINS = True
CORS_ORIGIN_ALLOW_ALL = True
CORS_ALLOW_CREDENTIALS = True

default_headers_custom = (
    "accept",
    "authorization",
    "content-type",
    "Language",
    "user-agent",
    "x-csrftoken",
    "x-requested-with",
)

CORS_ALLOW_HEADERS = default_headers_custom + (
    'cache-control',
)
