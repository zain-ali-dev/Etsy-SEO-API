// eStats API example in Go (standard library only).
//
//	export ESTATS_API_KEY="est_..."
//	go run .
//
// Docs: https://estats.info/developers
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"net/http"
	"os"
	"strconv"
	"strings"
	"time"
)

const apiBase = "https://estats.info/api/v1/agent/tools"

type Client struct {
	APIKey string
	Base   string
	HTTP   *http.Client
}

type envelope struct {
	OK      bool            `json:"ok"`
	Error   string          `json:"error"`
	Message string          `json:"message"`
	Result  json.RawMessage `json:"result"`
}

type APIError struct {
	Status        int
	Code, Message string
}

func (e *APIError) Error() string { return fmt.Sprintf("%d %s: %s", e.Status, e.Code, e.Message) }

func NewClient() (*Client, error) {
	key := os.Getenv("ESTATS_API_KEY")
	if !strings.HasPrefix(key, "est_") {
		return nil, fmt.Errorf("set ESTATS_API_KEY to your eStats API key (est_...)")
	}
	return &Client{APIKey: key, Base: apiBase, HTTP: &http.Client{Timeout: 120 * time.Second}}, nil
}

// Run calls one tool and decodes its result into out. It waits and retries on the rate limit.
func (c *Client) Run(tool string, params map[string]any, out any) error {
	if params == nil {
		params = map[string]any{}
	}
	body, _ := json.Marshal(params)
	for attempt := 0; ; attempt++ {
		req, _ := http.NewRequest(http.MethodPost, c.Base+"/"+tool, bytes.NewReader(body))
		req.Header.Set("Authorization", "Bearer "+c.APIKey)
		req.Header.Set("Content-Type", "application/json")
		resp, err := c.HTTP.Do(req)
		if err != nil {
			return err
		}
		var env envelope
		err = json.NewDecoder(resp.Body).Decode(&env)
		resp.Body.Close()
		if err != nil {
			return &APIError{resp.StatusCode, "bad_response", err.Error()}
		}
		if resp.StatusCode == http.StatusTooManyRequests && env.Error == "rate_limited" && attempt < 3 {
			wait, _ := strconv.Atoi(resp.Header.Get("Retry-After"))
			if wait <= 0 {
				wait = 5
			}
			time.Sleep(time.Duration(wait) * time.Second)
			continue
		}
		if !env.OK {
			return &APIError{resp.StatusCode, env.Error, env.Message}
		}
		return json.Unmarshal(env.Result, out)
	}
}

func main() {
	client, err := NewClient()
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}

	var tags map[string]any
	if err := client.Run("generate_tags", map[string]any{"product": "handmade ceramic coffee mug"}, &tags); err != nil {
		fmt.Fprintln(os.Stderr, "eStats error:", err)
		os.Exit(1)
	}
	fmt.Println("Tags:", tags["tags"])

	var research any
	if err := client.Run("keyword_research", map[string]any{"keyword": "personalized necklace"}, &research); err != nil {
		fmt.Fprintln(os.Stderr, "eStats error:", err)
		os.Exit(1)
	}
	pretty, _ := json.MarshalIndent(research, "", "  ")
	fmt.Println(string(pretty))

	// Long-running: generate an image, then poll until it's ready.
	var batch struct {
		BatchID string `json:"batch_id"`
		Status  string `json:"status"`
		Images  []struct {
			Status      string `json:"status"`
			DownloadURL string `json:"download_url"`
			SynthID     string `json:"synthid"`
		} `json:"images"`
	}
	err = client.Run("generate_image", map[string]any{
		"prompt": "gold name necklace on linen, soft daylight", "count": 1, "remove_synthid": true,
	}, &batch)
	for err == nil && batch.Status == "processing" {
		time.Sleep(20 * time.Second)
		err = client.Run("get_generated_images", map[string]any{"batch_id": batch.BatchID}, &batch)
	}
	if err != nil {
		fmt.Fprintln(os.Stderr, "eStats error:", err)
		os.Exit(1)
	}
	for _, img := range batch.Images {
		fmt.Println(img.Status, img.DownloadURL, "SynthID:", img.SynthID)
	}
}
