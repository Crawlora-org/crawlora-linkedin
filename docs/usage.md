# LinkedIn API endpoint reference and client usage

This reference lists all 5 public LinkedIn API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/linkedin`, `crawlora-linkedin`, and `crawlora-linkedin` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape LinkedIn locally; Crawlora is independent from and not endorsed by LinkedIn or its owners.

The package tracks the public API contract revision `sha256:d5eb9ef79f43996779511e0979473b9efa9bb7b316fa6331fa07c7d5d3ad9a40` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `linkedin`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `company` | `company` | `linkedin.company` | `GET /linkedin/company/{id}` | `id` (path, required) | Get LinkedIn Company info by ID |
| `product` | `product` | `linkedin.product` | `GET /linkedin/product/{id}` | `id` (path, required) | Get LinkedIn Product info by ID |
| `productCategories` | `product_categories` | `linkedin.product_categories` | `GET /linkedin/product/categories` | `keyword` (query, optional) | Discover LinkedIn product categories |
| `productsSearch` | `products_search` | `linkedin.products_search` | `GET /linkedin/products/search` | `keyword` (query, optional), `category_id` (query, optional), `start` (query, optional) | Search the LinkedIn product directory |
| `showcase` | `showcase` | `linkedin.showcase` | `GET /linkedin/showcase/{id}` | `id` (path, required) | Get Linkedin Showcase Page Info |

## Client forms

- JavaScript: import `LinkedInClient` (also exported as `Client`) from `@crawlora-org/linkedin`; use `new LinkedInClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `LinkedInClient` (also exported as `Client`) from `crawlora_linkedin`; use `with LinkedInClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncLinkedInClient`, used with `async with` and `await`.
- Rust: add `crawlora-linkedin` with Cargo; import `Client` and the generated operation parameter struct, then call `client.linkedin.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-linkedin/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
