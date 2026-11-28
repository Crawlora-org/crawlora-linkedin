"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class LinkedInClient(CrawloraClient):
    """Synchronous LinkedIn API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-linkedin-python/0.1.0')
        super().__init__(*args, **kwargs)

    def company(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('linkedin-company', params, response_type=response_type, timeout=timeout, headers=headers)

    def product_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('linkedin-product-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def product(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('linkedin-product', params, response_type=response_type, timeout=timeout, headers=headers)

    def products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('linkedin-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def showcase(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('linkedin-showcase', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncLinkedInClient(AsyncCrawloraClient):
    """Asynchronous LinkedIn API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-linkedin-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def company(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('linkedin-company', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('linkedin-product-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('linkedin-product', params, response_type=response_type, timeout=timeout, headers=headers)

    async def products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('linkedin-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def showcase(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('linkedin-showcase', params, response_type=response_type, timeout=timeout, headers=headers)
