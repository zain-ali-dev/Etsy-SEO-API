// Talk to the eStats MCP server with the official MCP TypeScript SDK.
//
//   npm install @modelcontextprotocol/sdk
//   ESTATS_API_KEY="est_..." node node_client.mjs
//
// Docs: https://estats.info/developers
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';

const url = new URL(process.env.ESTATS_MCP_URL || 'https://estats.info/mcp');
const transport = new StreamableHTTPClientTransport(url, {
  requestInit: { headers: { Authorization: `Bearer ${process.env.ESTATS_API_KEY}` } },
});

const client = new Client({ name: 'estats-example', version: '1.0.0' });
await client.connect(transport);

const { tools } = await client.listTools();
console.log(`${tools.length} tools:`, tools.map((t) => t.name).join(', '));

const result = await client.callTool({
  name: 'keyword_research',
  arguments: { keyword: 'personalized necklace' },
});
if (result.isError) console.error('Tool error:', result.content[0].text);
else console.log(JSON.stringify(result.structuredContent ?? JSON.parse(result.content[0].text), null, 2));

await client.close();
