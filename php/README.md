# Crawlora LinkedIn API client for PHP (`crawlora/linkedin`)

This PHP package calls Crawlora's hosted LinkedIn API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering public company and product catalogue data. It does not call or scrape LinkedIn directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-pricing)

## Install

```sh
composer require crawlora/linkedin
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Linkedin\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("linkedin-products-search", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported LinkedIn API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-linkedin/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/linkedin/company/{id}` | `linkedin-company` | Get LinkedIn Company info by ID |
| `GET` | `/linkedin/product/categories` | `linkedin-product-categories` | Discover LinkedIn product categories |
| `GET` | `/linkedin/product/{id}` | `linkedin-product` | Get LinkedIn Product info by ID |
| `GET` | `/linkedin/products/search` | `linkedin-products-search` | Search the LinkedIn product directory |
| `GET` | `/linkedin/showcase/{id}` | `linkedin-showcase` | Get Linkedin Showcase Page Info |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-linkedin). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-linkedin/blob/main/docs/usage.md).
