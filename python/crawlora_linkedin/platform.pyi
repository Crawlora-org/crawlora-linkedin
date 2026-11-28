from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelLinkedinShowcaseResponseDoc = TypedDict('ModelLinkedinShowcaseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLinkedinLinkedinCompanyResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLinkedinLinkedinCompanyResponse = TypedDict('ModelLinkedinLinkedinCompanyResponse', {
    'about': NotRequired[str],
    'affiliated_pages': NotRequired[list[ModelLinkedinPage]],
    'company_size': NotRequired[str],
    'follower_count': NotRequired[int],
    'founded_on': NotRequired[int],
    'headline': NotRequired[str],
    'headquarters': NotRequired[str],
    'industry': NotRequired[str],
    'link': NotRequired[str],
    'locations': NotRequired[list[ModelLinkedinLocation]],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'num_of_employees_on_linkedin': NotRequired[int],
    'products': NotRequired[list[ModelLinkedinProduct]],
    'similar_pages': NotRequired[list[ModelLinkedinPage]],
    'specialties': NotRequired[str],
    'type': NotRequired[str],
    'updates': NotRequired[list[ModelLinkedinUpdate]],
    'website': NotRequired[str],
}, total=False)

ModelLinkedinUpdate = TypedDict('ModelLinkedinUpdate', {
    'author': NotRequired[str],
    'author_link': NotRequired[str],
    'images': NotRequired[list[str]],
    'is_reposted': NotRequired[bool],
    'logo': NotRequired[str],
    'num_of_comments': NotRequired[int],
    'num_of_reactions': NotRequired[int],
    'post_link': NotRequired[str],
    'published_at': NotRequired[str],
    'summary': NotRequired[str],
    'videos': NotRequired[list[str]],
}, total=False)

ModelLinkedinPage = TypedDict('ModelLinkedinPage', {
    'address': NotRequired[str],
    'industry': NotRequired[str],
    'link': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLinkedinProduct = TypedDict('ModelLinkedinProduct', {
    'category_link': NotRequired[str],
    'category_name': NotRequired[str],
    'link': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLinkedinLocation = TypedDict('ModelLinkedinLocation', {
    'address': NotRequired[str],
    'is_primary': NotRequired[bool],
}, total=False)

ModelLinkedinProductsSearchResponseDoc = TypedDict('ModelLinkedinProductsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLinkedinProductsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLinkedinProductsSearchResponse = TypedDict('ModelLinkedinProductsSearchResponse', {
    'next_start': NotRequired[int],
    'products': NotRequired[list[ModelLinkedinProductSearchResultItem]],
    'start': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelLinkedinProductSearchResultItem = TypedDict('ModelLinkedinProductSearchResultItem', {
    'category_link': NotRequired[str],
    'category_name': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'link': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'organization_name': NotRequired[str],
}, total=False)

ModelLinkedinProductResponseDoc = TypedDict('ModelLinkedinProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLinkedinLinkedinProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLinkedinLinkedinProductResponse = TypedDict('ModelLinkedinLinkedinProductResponse', {
    'about': NotRequired[str],
    'category_link': NotRequired[str],
    'category_name': NotRequired[str],
    'cover_image': NotRequired[str],
    'external_link': NotRequired[str],
    'featured_customers': NotRequired[list[ModelLinkedinCustomer]],
    'link': NotRequired[str],
    'logo': NotRequired[str],
    'medias': NotRequired[list[ModelLinkedinMedia]],
    'name': NotRequired[str],
    'organization_link': NotRequired[str],
    'organization_name': NotRequired[str],
    'other_products': NotRequired[list[ModelLinkedinProduct]],
    'similar_products': NotRequired[list[ModelLinkedinProduct]],
}, total=False)

ModelLinkedinMedia = TypedDict('ModelLinkedinMedia', {
    'link': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLinkedinCustomer = TypedDict('ModelLinkedinCustomer', {
    'follower_count': NotRequired[int],
    'industry': NotRequired[str],
    'link': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLinkedinProductCategoriesResponseDoc = TypedDict('ModelLinkedinProductCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLinkedinProductCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLinkedinProductCategoriesResponse = TypedDict('ModelLinkedinProductCategoriesResponse', {
    'categories': NotRequired[list[ModelLinkedinProductCategoryItem]],
    'total': NotRequired[int],
}, total=False)

ModelLinkedinProductCategoryItem = TypedDict('ModelLinkedinProductCategoryItem', {
    'id': NotRequired[str],
    'link': NotRequired[str],
    'name': NotRequired[str],
    'universal_name': NotRequired[str],
    'urn': NotRequired[str],
}, total=False)

ModelLinkedinCompanyResponseDoc = TypedDict('ModelLinkedinCompanyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLinkedinLinkedinCompanyResponse],
    'msg': NotRequired[str],
}, total=False)

LinkedinCompanyResponse = ModelLinkedinCompanyResponseDoc
LinkedinCompanyParams = TypedDict('LinkedinCompanyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LinkedinProductCategoriesResponse = ModelLinkedinProductCategoriesResponseDoc
LinkedinProductCategoriesParams = TypedDict('LinkedinProductCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
}, total=False)

LinkedinProductResponse = ModelLinkedinProductResponseDoc
LinkedinProductParams = TypedDict('LinkedinProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LinkedinProductsSearchResponse = ModelLinkedinProductsSearchResponseDoc
LinkedinProductsSearchParams = TypedDict('LinkedinProductsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'category_id': NotRequired[str],
    'start': NotRequired[int],
}, total=False)

LinkedinShowcaseResponse = ModelLinkedinShowcaseResponseDoc
LinkedinShowcaseParams = TypedDict('LinkedinShowcaseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

class LinkedinGroup:
    @overload
    def company(self, **params: Unpack[LinkedinCompanyStreamParams]) -> BinaryIO: ...
    @overload
    def company(self, **params: Unpack[LinkedinCompanyTextResponseParams]) -> str: ...
    @overload
    def company(self, **params: Unpack[LinkedinCompanyDefaultParams]) -> LinkedinCompanyResponse: ...
    @overload
    def product_categories(self, **params: Unpack[LinkedinProductCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def product_categories(self, **params: Unpack[LinkedinProductCategoriesTextResponseParams]) -> str: ...
    @overload
    def product_categories(self, **params: Unpack[LinkedinProductCategoriesDefaultParams]) -> LinkedinProductCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[LinkedinProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[LinkedinProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[LinkedinProductDefaultParams]) -> LinkedinProductResponse: ...
    @overload
    def products_search(self, **params: Unpack[LinkedinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def products_search(self, **params: Unpack[LinkedinProductsSearchTextResponseParams]) -> str: ...
    @overload
    def products_search(self, **params: Unpack[LinkedinProductsSearchDefaultParams]) -> LinkedinProductsSearchResponse: ...
    @overload
    def showcase(self, **params: Unpack[LinkedinShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    def showcase(self, **params: Unpack[LinkedinShowcaseTextResponseParams]) -> str: ...
    @overload
    def showcase(self, **params: Unpack[LinkedinShowcaseDefaultParams]) -> LinkedinShowcaseResponse: ...

OperationId = Literal[
    'linkedin-company',
    'linkedin-product-categories',
    'linkedin-product',
    'linkedin-products-search',
    'linkedin-showcase',
]

class CrawloraClient:
    linkedin: LinkedinGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['linkedin-company'],
        params: LinkedinCompanyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinCompanyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['linkedin-product-categories'],
        params: LinkedinProductCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinProductCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['linkedin-product'],
        params: LinkedinProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['linkedin-products-search'],
        params: LinkedinProductsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinProductsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['linkedin-showcase'],
        params: LinkedinShowcaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinShowcaseResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['linkedin-company'],
        params: LinkedinCompanyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinCompanyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['linkedin-product-categories'],
        params: LinkedinProductCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinProductCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['linkedin-product'],
        params: LinkedinProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['linkedin-products-search'],
        params: LinkedinProductsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinProductsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['linkedin-showcase'],
        params: LinkedinShowcaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LinkedinShowcaseResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class LinkedInClient(CrawloraClient):
    def __enter__(self) -> LinkedInClient: ...
    @overload
    def company(self, **params: Unpack[LinkedinCompanyStreamParams]) -> BinaryIO: ...
    @overload
    def company(self, **params: Unpack[LinkedinCompanyTextResponseParams]) -> str: ...
    @overload
    def company(self, **params: Unpack[LinkedinCompanyDefaultParams]) -> LinkedinCompanyResponse: ...
    @overload
    def product_categories(self, **params: Unpack[LinkedinProductCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def product_categories(self, **params: Unpack[LinkedinProductCategoriesTextResponseParams]) -> str: ...
    @overload
    def product_categories(self, **params: Unpack[LinkedinProductCategoriesDefaultParams]) -> LinkedinProductCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[LinkedinProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[LinkedinProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[LinkedinProductDefaultParams]) -> LinkedinProductResponse: ...
    @overload
    def products_search(self, **params: Unpack[LinkedinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def products_search(self, **params: Unpack[LinkedinProductsSearchTextResponseParams]) -> str: ...
    @overload
    def products_search(self, **params: Unpack[LinkedinProductsSearchDefaultParams]) -> LinkedinProductsSearchResponse: ...
    @overload
    def showcase(self, **params: Unpack[LinkedinShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    def showcase(self, **params: Unpack[LinkedinShowcaseTextResponseParams]) -> str: ...
    @overload
    def showcase(self, **params: Unpack[LinkedinShowcaseDefaultParams]) -> LinkedinShowcaseResponse: ...

class AsyncLinkedInClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncLinkedInClient: ...
    linkedin: _AsyncLinkedinGroup
    @overload
    async def company(self, **params: Unpack[LinkedinCompanyStreamParams]) -> BinaryIO: ...
    @overload
    async def company(self, **params: Unpack[LinkedinCompanyTextResponseParams]) -> str: ...
    @overload
    async def company(self, **params: Unpack[LinkedinCompanyDefaultParams]) -> LinkedinCompanyResponse: ...
    @overload
    async def product_categories(self, **params: Unpack[LinkedinProductCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def product_categories(self, **params: Unpack[LinkedinProductCategoriesTextResponseParams]) -> str: ...
    @overload
    async def product_categories(self, **params: Unpack[LinkedinProductCategoriesDefaultParams]) -> LinkedinProductCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[LinkedinProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[LinkedinProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[LinkedinProductDefaultParams]) -> LinkedinProductResponse: ...
    @overload
    async def products_search(self, **params: Unpack[LinkedinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def products_search(self, **params: Unpack[LinkedinProductsSearchTextResponseParams]) -> str: ...
    @overload
    async def products_search(self, **params: Unpack[LinkedinProductsSearchDefaultParams]) -> LinkedinProductsSearchResponse: ...
    @overload
    async def showcase(self, **params: Unpack[LinkedinShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase(self, **params: Unpack[LinkedinShowcaseTextResponseParams]) -> str: ...
    @overload
    async def showcase(self, **params: Unpack[LinkedinShowcaseDefaultParams]) -> LinkedinShowcaseResponse: ...

class _AsyncLinkedinGroup:
    @overload
    async def company(self, **params: Unpack[LinkedinCompanyStreamParams]) -> BinaryIO: ...
    @overload
    async def company(self, **params: Unpack[LinkedinCompanyTextResponseParams]) -> str: ...
    @overload
    async def company(self, **params: Unpack[LinkedinCompanyDefaultParams]) -> LinkedinCompanyResponse: ...
    @overload
    async def product_categories(self, **params: Unpack[LinkedinProductCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def product_categories(self, **params: Unpack[LinkedinProductCategoriesTextResponseParams]) -> str: ...
    @overload
    async def product_categories(self, **params: Unpack[LinkedinProductCategoriesDefaultParams]) -> LinkedinProductCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[LinkedinProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[LinkedinProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[LinkedinProductDefaultParams]) -> LinkedinProductResponse: ...
    @overload
    async def products_search(self, **params: Unpack[LinkedinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def products_search(self, **params: Unpack[LinkedinProductsSearchTextResponseParams]) -> str: ...
    @overload
    async def products_search(self, **params: Unpack[LinkedinProductsSearchDefaultParams]) -> LinkedinProductsSearchResponse: ...
    @overload
    async def showcase(self, **params: Unpack[LinkedinShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase(self, **params: Unpack[LinkedinShowcaseTextResponseParams]) -> str: ...
    @overload
    async def showcase(self, **params: Unpack[LinkedinShowcaseDefaultParams]) -> LinkedinShowcaseResponse: ...

LinkedinCompanyDefaultParams = TypedDict('LinkedinCompanyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LinkedinCompanyTextResponseParams = TypedDict('LinkedinCompanyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LinkedinCompanyStreamParams = TypedDict('LinkedinCompanyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LinkedinProductCategoriesDefaultParams = TypedDict('LinkedinProductCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
}, total=False)

LinkedinProductCategoriesTextResponseParams = TypedDict('LinkedinProductCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
}, total=False)

LinkedinProductCategoriesStreamParams = TypedDict('LinkedinProductCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
}, total=False)

LinkedinProductDefaultParams = TypedDict('LinkedinProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LinkedinProductTextResponseParams = TypedDict('LinkedinProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LinkedinProductStreamParams = TypedDict('LinkedinProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LinkedinProductsSearchDefaultParams = TypedDict('LinkedinProductsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'category_id': NotRequired[str],
    'start': NotRequired[int],
}, total=False)

LinkedinProductsSearchTextResponseParams = TypedDict('LinkedinProductsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'category_id': NotRequired[str],
    'start': NotRequired[int],
}, total=False)

LinkedinProductsSearchStreamParams = TypedDict('LinkedinProductsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'category_id': NotRequired[str],
    'start': NotRequired[int],
}, total=False)

LinkedinShowcaseDefaultParams = TypedDict('LinkedinShowcaseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LinkedinShowcaseTextResponseParams = TypedDict('LinkedinShowcaseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LinkedinShowcaseStreamParams = TypedDict('LinkedinShowcaseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)
