# Crawlora LinkedIn API client for Ruby (`crawlora-linkedin`)

This Ruby gem calls Crawlora's hosted LinkedIn API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering public company and product catalogue data; it does not call or scrape LinkedIn directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-pricing)

## Install

```ruby
gem "crawlora-linkedin"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/linkedin"

client = Crawlora::Linkedin::Client.new
result = client.request("linkedin-products-search", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 5 API operations.

```ruby
client = Crawlora::Linkedin::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported LinkedIn API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-linkedin/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/linkedin/company/{id}` | `linkedin-company` | Get LinkedIn Company info by ID |
| `GET` | `/linkedin/product/categories` | `linkedin-product-categories` | Discover LinkedIn product categories |
| `GET` | `/linkedin/product/{id}` | `linkedin-product` | Get LinkedIn Product info by ID |
| `GET` | `/linkedin/products/search` | `linkedin-products-search` | Search the LinkedIn product directory |
| `GET` | `/linkedin/showcase/{id}` | `linkedin-showcase` | Get Linkedin Showcase Page Info |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-linkedin) for account setup, the API operation reference, and release history.
