require_relative "lib/crawlora/linkedin/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-linkedin"
  spec.version = Crawlora::Linkedin::VERSION
  spec.summary = "LinkedIn API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted LinkedIn API. Access public company and product catalogue data. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=linkedin-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-linkedin", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-linkedin/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
