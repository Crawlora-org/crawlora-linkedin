use crawlora_linkedin::{
    Client, LinkedinProductCategoriesParams, ModelLinkedinProductCategoriesResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .linkedin
        .product_categories(LinkedinProductCategoriesParams {
            ..Default::default()
        })
        .await?;
    let data: ModelLinkedinProductCategoriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
