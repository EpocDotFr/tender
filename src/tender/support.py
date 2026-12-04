from urllib.parse import uses_relative, uses_netloc
from typing import NamedTuple, Dict
import ssl

uses_relative.append('gemini')
uses_netloc.append('gemini')


def create_default_ssl_context() -> ssl.SSLContext:
    """Create a bare-minimum, Gemini-compliant SSL context.

      - The minimum TLS version is set to 1.2
      - Default certs are loaded
      - Hostname verification is disabled
      - Server certificates are not verified
    """
    ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ssl_context.minimum_version = ssl.TLSVersion.TLSv1_2
    ssl_context.load_default_certs(ssl.Purpose.SERVER_AUTH)
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    return ssl_context


class MimeType(NamedTuple):
    """A named tuple representing a parsed MIME type."""

    media_type: str
    """The actual MIME type (e.g. `text/gemini`)."""

    parameters: Dict[str, str]
    """The associated parameters (e.g. `{'charset': 'utf-8', 'lang': 'fr'}`)."""
