# LinkedIn clients for Crawlora

Official Crawlora client packages for the hosted LinkedIn API. Access 5 API endpoints covering public company and product catalogue data from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape LinkedIn locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by LinkedIn or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/linkedin`](javascript/README.md)
- Python: [`crawlora-linkedin`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-linkedin`](go.mod)
- Ruby: [`crawlora-linkedin`](ruby/README.md)
- Java: [`net.crawlora:crawlora-linkedin:0.1.0`](java/README.md)
- PHP: [`crawlora/linkedin`](php/README.md)
- Rust: [`crawlora-linkedin`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public LinkedIn API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/linkedin/company/{id}` | `linkedin-company` | Get LinkedIn Company info by ID |
| `GET` | `/linkedin/product/categories` | `linkedin-product-categories` | Discover LinkedIn product categories |
| `GET` | `/linkedin/product/{id}` | `linkedin-product` | Get LinkedIn Product info by ID |
| `GET` | `/linkedin/products/search` | `linkedin-products-search` | Search the LinkedIn product directory |
| `GET` | `/linkedin/showcase/{id}` | `linkedin-showcase` | Get Linkedin Showcase Page Info |

## License

MIT. See [LICENSE](LICENSE).
