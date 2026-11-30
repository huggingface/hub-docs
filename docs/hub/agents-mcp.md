# Hugging Face MCP Server

The Hugging Face MCP (Model Context Protocol) Server connects your MCP‑compatible AI assistant (for example Codex, Cursor, VS Code extensions, Zed, ChatGPT or Claude Desktop) directly to the Hugging Face Hub. Once connected, your assistant can search and explore Hub resources and use community tools, all from within your editor, chat or CLI.

## What you can do

- Search and explore Hub resources: models, datasets, Spaces, papers and more.
- Search the Hugging Face documentation with natural language queries.
- Schedule and run Jobs and use Sandboxes.
- Run community tools via MCP‑compatible Gradio apps hosted on [Spaces](https://hf.co/spaces), either dynamically at runtime or by connecting specific Spaces.
- Bring results back into your assistant with metadata, links, and context.

## Get started

1. Open your [MCP settings](https://huggingface.co/settings/mcp) while logged in and go to **Setup with your AI assistant**.

2. Pick your client: select your MCP‑compatible client (for example Cursor, VS Code, Zed, Claude Desktop). The page shows client‑specific instructions and a ready‑to‑copy configuration snippet.

3. Paste and restart: copy the snippet into your client’s MCP configuration, save, and restart/reload the client. You should see “Hugging Face” (or similar) listed as a connected MCP server in your client.

4. Authenticate and choose permissions: if your client connects via OAuth (for example `https://huggingface.co/mcp?login`), complete the Hugging Face consent flow to grant the scopes your assistant needs.

> [!TIP]
> The settings page generates the exact configuration your client expects under **Setup with your AI assistant**. Use it rather than writing config by hand.

<!-- TODO: replace hf-mcp-settings-new.png screenshot once updated /settings/mcp UI lands -->
![MCP Settings Example](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hf-mcp-settings-new.png)

### Authentication & OAuth consent scopes

MCP tools (for both Programmatic Tool Calling and standard/legacy MCP modes) are served automatically based on your **authentication scope** rather than tool checkboxes in `/settings/mcp`:

- **Anonymous access** (no token): exposes public read tools (`hf_fs`, `hub_repo_details`, documentation search, and public Space discovery).
- **Access token (`HF_TOKEN`)**: exposes tools matching your token's permissions (read tokens grant repository and account read tools; write tokens also enable repository writes, Jobs, and Sandboxes).
- **OAuth / CIMD login**: when connecting an MCP client through the OAuth consent screen, you can choose which permission sections to grant:
  - **Read access to repositories** (`read-repos`) — included by default.
  - **Create Repositories and Write Files** (`write-repos` + `contribute-repos`) — optional selectable section.
  - **Run and manage Jobs and Sandboxes** (`jobs`) — optional selectable section.

Your `/settings/mcp` page is used for client setup snippets (**Setup with your AI assistant**) and optional **Experimental** feature toggles (the only settings exposed via `/api/settings/mcp`).

## Using the server

After connecting, ask your assistant to use the Hugging Face tools. Example prompts:

- “Search Hugging Face models for Qwen 3.6 Quantizations.”
- “Find a Space that can transcribe audio files.”
- “Show datasets about weather time‑series.”
- “Create a 1024 x 1024 image of a cat ghibli style.”
- "How do I use LoRA adapters with PEFT?" (uses Documentation Semantic Search)
- "Find papers about vision-language models."

Your assistant will navigate the Hub using the tools automatically exposed by the MCP Server for your authentication scope and return results (titles, owners, downloads, links, and so on). You can then open the resource on the Hub or continue iterating in the same chat.

![HF MCP with Spaces in VS Code](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hf-mcp-vscode.png)

## Built-in Tools

Built-in tools are enabled automatically according to the scopes granted during OAuth consent or the permissions of your `HF_TOKEN`—you no longer need to toggle them in `/settings/mcp`.

Most Hub tasks can be efficiently completed with `hf_fs` (which lets your assistant navigate the Hub, including semantic searches of documentation and Spaces) and `hub_repo_details` (**Hub Repository Details**, enabled by default).

| Capability | Required Scope / Token | Description |
|------------|------------------------|-------------|
| **Hub Navigation & Details** (`hf_fs`, `hub_repo_details`) | Anonymous or `read-repos` (default) | Navigate the Hub, inspect repository details, and run semantic searches across docs and Spaces. |
| **Create Repositories and Write Files** | `write-repos` + `contribute-repos` (or write `HF_TOKEN`) | Create repositories and write files to repositories. |
| **Jobs and Sandboxes** | `jobs` (or write `HF_TOKEN`) | Run, monitor, and schedule Jobs on Hugging Face infrastructure, and create and manage **Sandboxes** (now graduated out of Experimental). |

> [!NOTE]
> **Hub Repository Search** (`hub_repo_search`) is deprecated and superseded by `hf_fs` and `hub_repo_details`.

> [!TIP]
> Optional **Experimental** features are added from time to time and can be toggled in your [MCP settings](https://huggingface.co/settings/mcp) (`/api/settings/mcp`). Try them and share feedback on whether they improve your experience [here](https://huggingface.co/spaces/huggingface/HuggingDiscussions/discussions/69).

## Community tools (Spaces)

You can use MCP‑compatible Gradio Spaces built by the community directly from your assistant without manually adding them in `/settings/mcp`:

- **Discover and invoke dynamically (`dynamic_space`)**: Your assistant can search [MCP-compatible Spaces](https://huggingface.co/spaces?filter=mcp-server) and call them on the fly at runtime via the built-in `dynamic_space` tool.
- **Connect specific Spaces via URL parameter**: Append `?gradio=<owner>/<space>` to the MCP server URL (for example, `https://huggingface.co/mcp?gradio=evalstate/flux1_schnell`) to expose a Space's tools directly in your client. You can pass multiple Spaces or combine with `?no_image_content=true` if your MCP client has limited image support and you prefer text-only responses.
- **Connect directly to a Space's MCP endpoint**: Every MCP-enabled Gradio Space also exposes its own MCP endpoint (`https://<space-subdomain>.hf.space/gradio_api/mcp/...`) that you can configure directly in any MCP client.

Gradio MCP apps expose their functions as tools (with arguments and descriptions) so your assistant can call them directly.

Check out our dedicated guide for [Spaces as MCP servers](./spaces-mcp-servers) for examples and instructions on building your own MCP-enabled Space.

## Learn more

- Settings and client setup: https://huggingface.co/settings/mcp
- Changelog announcement: https://huggingface.co/changelog/hf-mcp-server
- Hugging Face MCP Server: https://huggingface.co/mcp
- Build your own MCP Server with Gradio Spaces: https://www.gradio.app/guides/building-mcp-server-with-gradio
