# @crawlora-org/linkedin — LinkedIn API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted LinkedIn API.
It exposes 5 API endpoints for public company and product catalogue data through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-javascript-homepage). It does not run a browser or scrape LinkedIn locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by LinkedIn or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-javascript-pricing)

## Install

```sh
npm install @crawlora-org/linkedin
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { LinkedInClient } from "@crawlora-org/linkedin";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LinkedInClient({ apiKey });
const result1 = await client.productCategories({});
console.log(result1);
const result2 = await client.company({ id: "microsoft" });
console.log(result2);
```

The client also exports `Client` as an alias for `LinkedInClient`. Operation
methods are available directly in camelCase and through the `linkedin`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-linkedin/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-linkedin/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported LinkedIn API endpoints

This package exposes each route below as a direct method and through the `linkedin` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-linkedin/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/linkedin/company/{id}` | `linkedin-company` | Get LinkedIn Company info by ID |
| `GET` | `/linkedin/product/categories` | `linkedin-product-categories` | Discover LinkedIn product categories |
| `GET` | `/linkedin/product/{id}` | `linkedin-product` | Get LinkedIn Product info by ID |
| `GET` | `/linkedin/products/search` | `linkedin-products-search` | Search the LinkedIn product directory |
| `GET` | `/linkedin/showcase/{id}` | `linkedin-showcase` | Get Linkedin Showcase Page Info |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
