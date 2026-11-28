# Crawlora LinkedIn Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin | `linkedin.company` | `linkedin-company` | `GET /linkedin/company/{id}` | `id` (path String required) | `ApiKeyAuth` | `LinkedinCompanyResponse` |  |
| linkedin | `linkedin.product_categories` | `linkedin-product-categories` | `GET /linkedin/product/categories` | `keyword` (query String) | `ApiKeyAuth` | `LinkedinProductCategoriesResponse` |  |
| linkedin | `linkedin.product` | `linkedin-product` | `GET /linkedin/product/{id}` | `id` (path String required) | `ApiKeyAuth` | `LinkedinProductResponse` |  |
| linkedin | `linkedin.products_search` | `linkedin-products-search` | `GET /linkedin/products/search` | `keyword` (query String)<br>`category_id` (query String)<br>`start` (query i64) | `ApiKeyAuth` | `LinkedinProductsSearchResponse` |  |
| linkedin | `linkedin.showcase` | `linkedin-showcase` | `GET /linkedin/showcase/{id}` | `id` (path String required) | `ApiKeyAuth` | `LinkedinShowcaseResponse` |  |
