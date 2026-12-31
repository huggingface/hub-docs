# Agents

Hugging Face provides tools and protocols that connect AI agents directly to the Hub. Whether you're chatting with Claude, building with Codex, or developing custom agents, you can access models, datasets, Spaces, and community tools. This page covers connecting your [chat agents](#chat-with-hugging-face) and [coding agents](#coding-agents) to the Hub. 

| Page | Description |
| ---- | ----------- |
| [CLI](./agents-cli) | Give your agent the `hf` CLI with a built-in Skill |
| [MCP Server](./agents-mcp) | Connect any MCP-compatible client to the Hub |
| [Skills](./agents-skills) | Task-specific guidance for AI/ML workflows |
| [SDK](./agents-sdk) | Build agents programmatically with Python or JavaScript |
| [Local Agents](./agents-local) | Run fully local agents with llama.cpp and Pi |
| [Agent Traces](./agent-traces) | View Claude Code, Codex, and Pi sessions on the Hub |

## Chat with Hugging Face

Connect your AI assistant directly to the Hugging Face Hub using the Model Context Protocol (MCP). Once connected, you can search models, explore datasets, generate images, and use community tools—all from within your chat interface.

### Supported Assistants

The HF MCP Server works with any MCP-compatible client:
- **ChatGPT** (via plugins)
- **Claude Desktop**
- **Custom MCP clients**

### Setup

#### 1. Open MCP Settings

Visit [huggingface.co/settings/mcp](https://huggingface.co/settings/mcp) while logged in.

#### 2. Select Your Client

Choose your MCP-compatible client from the list. The page shows client-specific instructions and a ready-to-copy configuration snippet.

#### 3. Configure and Restart

Copy the configuration snippet into your client's MCP settings, save, and restart your client.

> [!TIP]
> The settings page generates the exact configuration your client expects. Use it rather than writing config by hand.

### What You Can Do

Once connected, ask your assistant to use Hugging Face tools (available tools are determined automatically by your authentication scope):

| Task | Example Prompt |
| ---- | -------------- |
| Search models | "Find Qwen 3 quantizations on Hugging Face" |
| Explore datasets | "Show datasets about weather time-series" |
| Find Spaces | "Find a Space that can transcribe audio files" |
| Generate images | "Create a 1024x1024 image of a cat in Ghibli style" |
| Search papers | "Find recent papers on vision-language models" |

Your assistant calls MCP tools exposed by the Hugging Face server and returns results with metadata, links, and context.

### Add Community Tools

Use MCP-compatible Gradio Spaces directly from your assistant:

1. Browse [Spaces with MCP support](https://huggingface.co/spaces?filter=mcp-server)
2. When authenticated (OAuth sign-in or a read `HF_TOKEN`), let your assistant discover and invoke them dynamically via `dynamic_space`; attach specific Spaces with `?gradio=<owner>/<space>` on `https://huggingface.co/mcp` (works anonymously for public Spaces); or connect directly to a Space's Streamable HTTP MCP endpoint (`/gradio_api/mcp/`, or `/gradio_api/mcp/sse` for legacy SSE clients where supported)

Gradio MCP apps expose their functions as tools with arguments and descriptions, so your assistant can call them directly. See [Spaces as MCP servers](./spaces-mcp-servers) for details.

### Learn More

- [MCP Server Guide](./agents-mcp) - Detailed setup and configuration
- [HF MCP Settings](https://huggingface.co/settings/mcp) - Configure your client
- [MCP-compatible Spaces](https://huggingface.co/spaces?filter=mcp-server) - Community tools

## Coding Agents

Integrate Hugging Face into your coding workflow with the MCP Server and Skills. Access models, datasets, and ML tools directly from your IDE or coding agent. For example, we cover these coding agents and more with MCP and/or Skills:

| Coding Agent | Integration Method |
| ------------ | ------------------ |
| [Claude Code](https://code.claude.com/docs) | MCP Server + Skills |
| [OpenAI Codex](https://openai.com/codex/) | MCP Server + Skills |
| [Open Code](https://opencode.ai/) | MCP Server + Skills |
| [Cursor](https://www.cursor.com/) | MCP Server + Skills |
| [VS Code](https://code.visualstudio.com/) | MCP Server |
| [Gemini CLI](https://geminicli.com/) | MCP Server |
| [Zed](https://zed.dev/) | MCP Server |

### Quick Setup

#### MCP Server

The MCP Server gives your coding agent access to Hub search, Spaces, and community tools.

**Cursor / VS Code / Zed:**

1. Visit [huggingface.co/settings/mcp](https://huggingface.co/settings/mcp)
2. Select your IDE from the list (or choose **Other Client** for editors without a dedicated entry, such as Zed)
3. Copy the configuration snippet
4. Add it to your IDE's MCP settings
5. Restart the IDE

**Claude Code:**

```bash
claude mcp add hf-mcp-server -t http "https://huggingface.co/mcp?login"
```

#### Skills

Skills provide task-specific guidance for AI/ML workflows. They work alongside MCP or standalone.

```bash
# start claude 
claude

# install the skills marketplace plugin
/plugin marketplace add huggingface/skills
```

Then, to install a Skill specification:
```bash
/plugin install hf-cli@huggingface-skills
```

See the [Skills Guide](./agents-skills) for available skills and usage.

### What You Can Do

Once configured, your coding agent can:

| Capability | Example |
| ---------- | ------- |
| Search the Hub | "Find a code generation model under 7B parameters" |
| Generate images | "Create a diagram of a transformer architecture" |
| Explore datasets | "What datasets are available for sentiment analysis?" |
| Run Spaces | "Use the Whisper Space to transcribe this audio file" |
| Get documentation | "How do I fine-tune a model with transformers?" |

### Environment Configuration

#### Authentication

Set your Hugging Face token as an environment variable:

```bash
export HF_TOKEN="hf_..."
```

Or authenticate via the [CLI](./agents-cli):

```bash
hf auth login
```

#### Adding Community Tools

Use MCP-compatible Gradio Spaces directly from your coding agent:

1. Browse [Spaces with MCP support](https://huggingface.co/spaces?filter=mcp-server)
2. Invoke them dynamically via `dynamic_space` (requires OAuth sign-in or a read `HF_TOKEN`), pass `?gradio=<owner>/<space>` to `https://huggingface.co/mcp` (works anonymously for public Spaces), or connect directly to a Space's Streamable HTTP MCP endpoint (`/gradio_api/mcp/`, or `/gradio_api/mcp/sse` for legacy SSE clients where supported) — see [Spaces as MCP servers](./spaces-mcp-servers)

### Example Workflow

```text
You: Find a text classification model that works well on short texts

Agent: [Searches Hugging Face Hub]
       Found several options:
       - distilbert-base-uncased-finetuned-sst-2-english (sentiment)
       - facebook/bart-large-mnli (zero-shot)
       ...

You: Show me how to use the first one

Agent: [Fetches documentation]
       Here's how to use it with transformers:
       
       from transformers import pipeline
       classifier = pipeline("sentiment-analysis", 
                            model="distilbert-base-uncased-finetuned-sst-2-english")
       result = classifier("I love this product!")
```

## Register your agent harness

Hugging Face maintains a public registry of agent harnesses, the coding agents and tools that interact with the Hub (Claude Code, Codex, Cursor, and more). When `huggingface_hub` detects it is running inside a registered harness, it reports it via the user agent on Hub requests. Registering your harness means this activity is attributed to your tool by name and gives your project a friendly display label, links back to your docs and repository, and a place in the public [agent usage dataset](https://huggingface.co/datasets/huggingface/agent-usage) — unregistered tools are only counted in its aggregate `unknown` share.

To register a harness, open a Pull Request adding an entry to [`agent-harnesses.ts`](https://github.com/huggingface/huggingface.js/blob/main/packages/tasks/src/agent-harnesses.ts) in the `@huggingface/tasks` package:

- the harness id (the entry key) should be lowercased and hyphen-separated (example: `"claude-code"`).
- set `prettyLabel` with user-friendly casing (example: `Claude Code`).
- (optional) set `repoUrl` with a link to the harness source code (usually a GitHub repository).
- (optional) set `docsUrl` with a link to the harness documentation or website.
- (optional) set `description` with a short, one-line explanation of the harness.
- define how your harness is detected from the environment:
  - If your harness sets one of the standard environment variables (`AI_AGENT` or `AGENT`), its value is used directly as the identifier and no extra config is needed.
  - Otherwise, set `envVars` to map environment variable names to value patterns. Use `"*"` to match any non-empty value, an exact string for an exact match, or `"<prefix>*"` for prefix matching.

And that's it! Once the PR is merged, `huggingface_hub` traffic (including the `hf` CLI) from your agent harness is attributed to it by name, and it appears in the [agent usage dataset](https://huggingface.co/datasets/huggingface/agent-usage) from the next monthly update.

## Next Steps

- [CLI](./agents-cli) - Command-line interface for Hub operations
- [MCP Server](./agents-mcp) - Connect any MCP-compatible AI assistant to the Hub
- [Skills](./agents-skills) - Pre-built capabilities for coding agents
- [SDK](./agents-sdk) - Python and JavaScript libraries for building agents
