import { LinkedInClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LinkedInClient({ apiKey });

  const productCategories = await client.productCategories({  });
  console.log("productCategories", productCategories);
  const company = await client.company({ id: "microsoft" });
  console.log("company", company);
