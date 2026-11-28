# Crawlora LinkedIn JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin | `linkedin.company` | `linkedin-company` | `GET /linkedin/company/{id}` | `id` (path string required) | `ApiKeyAuth` | `LinkedinCompanyResponse` |  |
| linkedin | `linkedin.productCategories` | `linkedin-product-categories` | `GET /linkedin/product/categories` | `keyword` (query string) | `ApiKeyAuth` | `LinkedinProductCategoriesResponse` |  |
| linkedin | `linkedin.product` | `linkedin-product` | `GET /linkedin/product/{id}` | `id` (path string required) | `ApiKeyAuth` | `LinkedinProductResponse` |  |
| linkedin | `linkedin.productsSearch` | `linkedin-products-search` | `GET /linkedin/products/search` | `keyword` (query string)<br>`category_id` (query string)<br>`start` (query number) | `ApiKeyAuth` | `LinkedinProductsSearchResponse` |  |
| linkedin | `linkedin.showcase` | `linkedin-showcase` | `GET /linkedin/showcase/{id}` | `id` (path string required) | `ApiKeyAuth` | `LinkedinShowcaseResponse` |  |
