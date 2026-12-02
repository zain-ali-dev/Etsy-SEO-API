# eStats API example in Ruby (standard library only).
#
#   export ESTATS_API_KEY="est_..."
#   ruby estats.rb
#
# Docs: https://estats.info/developers
require "json"
require "net/http"
require "uri"

class Estats
  API_BASE = "https://estats.info/api/v1/agent/tools".freeze

  class Error < StandardError
    attr_reader :code, :status

    def initialize(code, message, status)
      super("#{code}: #{message}")
      @code = code
      @status = status
    end
  end

  def initialize(api_key: ENV["ESTATS_API_KEY"], base: API_BASE)
    raise ArgumentError, "Set ESTATS_API_KEY to your eStats API key (est_...)." unless api_key.to_s.start_with?("est_")

    @api_key = api_key
    @base = base
  end

  # Run one tool and return its result. Waits and retries when the rate limit is hit.
  def run(tool, params = {})
    4.times do |attempt|
      res, data = post("#{@base}/#{tool}", params)
      if res.code == "429" && data["error"] == "rate_limited" && attempt < 3
        sleep((res["Retry-After"] || 5).to_i)
        next
      end
      raise Error.new(data["error"], data["message"], res.code.to_i) unless data["ok"]

      return data["result"]
    end
  end

  # Run a long-running tool, then poll its check tool while the status is "processing".
  def run_until_done(tool, check_tool, id_field, params = {}, poll: 20)
    result = run(tool, params)
    while result.is_a?(Hash) && result["status"] == "processing"
      sleep poll
      result = run(check_tool, id_field => result[id_field])
    end
    result
  end

  private

  def post(url, body)
    uri = URI(url)
    req = Net::HTTP::Post.new(uri, "Authorization" => "Bearer #{@api_key}", "Content-Type" => "application/json")
    req.body = JSON.generate(body)
    res = Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https", read_timeout: 120) { |http| http.request(req) }
    data = begin
      JSON.parse(res.body)
    rescue JSON::ParserError
      { "ok" => false, "error" => "bad_response", "message" => "HTTP #{res.code}" }
    end
    [res, data]
  end
end

if $PROGRAM_NAME == __FILE__
  estats = Estats.new
  begin
    puts JSON.pretty_generate(estats.run("generate_seo_meta", product: "minimalist gold bar necklace with initials"))
    puts JSON.pretty_generate(estats.run("product_research", query: "gold name necklaces under $40", limit: 5))
    puts JSON.pretty_generate(estats.run("get_usage"))
  rescue Estats::Error => e
    warn "eStats error (#{e.status} #{e.code}): #{e.message}"
    exit 1
  end
end
