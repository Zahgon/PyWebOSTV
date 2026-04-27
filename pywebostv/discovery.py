import socket
try:
    from urlparse import urlparse
except ImportError:
    from urllib.parse import urlparse

import requests


def read_location(resp, keyword=None):
    pass


def validate_location(location, keyword, timeout=5):
    pass


# Adapted from Dan Krause (https://gist.github.com/dankrause/6000248)
def discover(service, keyword=None, hosts=False, retries=1, timeout=5, mx=3):
    pass
