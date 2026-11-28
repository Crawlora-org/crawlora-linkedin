import { LinkedInClient } from "../src/index.js";

const client = new LinkedInClient({ apiKey: "test-key" });
void client.company({"id": "sample"});
void client.request("linkedin-company", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("linkedin-company", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("linkedin-company", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.company({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("linkedin-company", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("linkedin-company", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.productCategories();
void client.request("linkedin-product-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.company();
