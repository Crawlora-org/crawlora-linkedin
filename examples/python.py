import os

from crawlora_linkedin import LinkedInClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LinkedInClient(api_key=api_key) as client:
    product_categories = client.product_categories()
    print('product_categories', product_categories)
    company = client.company(id='microsoft')
    print('company', company)
