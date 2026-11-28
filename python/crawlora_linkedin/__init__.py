"""Typed LinkedIn client for the Crawlora hosted API."""

from .platform import LinkedInClient, AsyncLinkedInClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LinkedInClient
AsyncClient = AsyncLinkedInClient
__version__ = '0.1.0'
DISPLAY_NAME = 'LinkedIn'
PLATFORM = 'linkedin'
CONTRACT_REVISION = 'sha256:d5eb9ef79f43996779511e0979473b9efa9bb7b316fa6331fa07c7d5d3ad9a40'

__all__ = [
    "LinkedInClient", "AsyncLinkedInClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
