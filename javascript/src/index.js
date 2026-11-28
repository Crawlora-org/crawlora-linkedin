import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class LinkedInClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-linkedin-js/0.1.0" });
    this["company"] = (...args) => this.request("linkedin-company", ...args);
    this["productCategories"] = (...args) => this.request("linkedin-product-categories", ...args);
    this["product"] = (...args) => this.request("linkedin-product", ...args);
    this["productsSearch"] = (...args) => this.request("linkedin-products-search", ...args);
    this["showcase"] = (...args) => this.request("linkedin-showcase", ...args);
  }
}

export { LinkedInClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default LinkedInClient;
