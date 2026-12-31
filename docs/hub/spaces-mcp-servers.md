# Spaces as MCP servers

Any public Gradio Space with a visible `MCP` badge exposes its functions as callable MCP tools that you can use from any MCP-compatible client—without writing a single line of code.

## Setup your MCP Client

From your [Hub MCP settings](https://huggingface.co/settings/mcp), open **Setup with your AI assistant**, select your MCP client (VS Code, Cursor, Claude Code, etc., or **Other Client**), and follow the setup instructions.

> [!TIP]
> Anonymous connections can search public Hub content and Spaces and invoke explicitly attached public `?gradio=<owner>/<space>` Space tools. Authenticating via OAuth (default baseline grant `openid profile read-mcp read-repos`, shown as **Read access to repositories**) or an `HF_TOKEN` with **READ** permissions is required for the `dynamic_space` tool, to use your ZeroGPU quota, or to access private Spaces. If you prefer a token, you can <a href="https://huggingface.co/settings/tokens/new?tokenType=read" target="_blank">create a new "Read" access token here</a>.

## Connect to MCP-compatible Spaces

Browse [Spaces with MCP support](https://huggingface.co/spaces?filter=mcp-server) or look for the grey **MCP** badge on any Space card. There are three ways to use an MCP-compatible Space from your client:

1. **Dynamic discovery via the Hugging Face MCP Server (`dynamic_space`, standard MCP)**: When authenticated with OAuth or a read `HF_TOKEN` on `https://huggingface.co/mcp`, your assistant can discover and invoke MCP-compatible Spaces on the fly using the standard MCP `dynamic_space` tool—no extra configuration required. (Programmatic Tool Calling uses its own Space tools, such as `hf_space_tools` and `hf_space_invoke`.)
2. **Attach specific Spaces via URL query parameters (standard MCP)**: Pass one or more comma-separated Spaces directly in the Hugging Face MCP Server URL with `?gradio=<owner>/<space>` (public Spaces attached this way also work anonymously):
   ```text
   https://huggingface.co/mcp?gradio=evalstate/flux1_schnell
   ```
   To attach multiple Spaces or strip embedded image content blocks from tool responses (for clients with limited image support), combine parameters with `&` (never a second `?`):
   ```text
   https://huggingface.co/mcp?gradio=owner/a,owner/b&no_image_content=true
   ```
   When preserving OAuth login:
   ```text
   https://huggingface.co/mcp?login&gradio=owner/space&no_image_content=true
   ```
3. **Connect directly to a Space's MCP endpoint**: MCP-enabled Gradio Spaces expose a Streamable HTTP MCP endpoint at `https://<space-subdomain>.hf.space/gradio_api/mcp/` (legacy SSE clients may use `/gradio_api/mcp/sse` where supported by the Space's Gradio version), which you can add directly to your MCP client configuration.

See also [Spaces as Agent Tools](./spaces-agents) for additional ways to use Spaces with AI agents.

## Use Spaces from your MCP client

Once connected, your MCP client can list and call the tools exposed by the Space (or discover them dynamically via `dynamic_space` when authenticated). Restart or reload your client if you update its MCP server URL configuration.

> [!TIP]
> For ZeroGPU Spaces, your quota will be used when the tool is called, if you run out of quota you can <a href="https://huggingface.co/subscribe/pro?from=ZeroGPU" target="_blank">subscribe to PRO</a> to get 40 minutes of daily quota (x8 more quota than free users). For example your PRO account lets you generate up to 600 images per day using FLUX.1-schnell.

## Build your own MCP-compatible Gradio Space

To create your own MCP-enabled Space, you need to [Create a new Gradio Space](https://huggingface.co/new-space?sdk=gradio) then make sure to enable MCP support in the code. Get started with [Gradio Spaces](https://huggingface.co/docs/hub/en/spaces-sdks-gradio) and make sure to check the [detailed MCP guide](https://www.gradio.app/guides/building-mcp-server-with-gradio) for more details.


First, install Gradio with MCP support:
```bash
pip install "gradio[mcp]"
```

Then create your app with clear type hints and docstrings:

```python
import gradio as gr

def letter_counter(word: str, letter: str) -> int:
    """Count occurrences of a letter in a word.
    
    Args:
        word: The word to search in
        letter: The letter to count
        
    Returns:
        Number of times the letter appears in the word
    """
    return word.lower().count(letter.lower())

demo = gr.Interface(fn=letter_counter,
                    inputs=["text", "text"],
                    outputs="number")
demo.launch(mcp_server=True)   # exposes an MCP schema automatically
```

Push the app to a **Gradio Space** and it will automatically receive the **MCP** badge. Anyone can then connect to it from an MCP client or invoke it via the Hugging Face MCP Server.

> [!TIP]
> It's also quite easy to convert an existing Gradio Space to MCP server. Duplicate it from the context menu then just add the <code>mcp_server=True</code> parameter to your <code>launch()</code> method, and ensure your functions have clear type hints and docstrings - you can use AI tools to automate this quite easily (<a href="https://huggingface.co/spaces/Lightricks/ltx-video-distilled/discussions/22/files" target="_blank">example</a> of AI generated docstrings).

## Be creative by mixing Spaces!

As Hugging Face Spaces is the largest directory of AI apps, you can find many creative tools that can be used as MCP tools. Mixing and matching different Spaces can lead to powerful and creative workflows.


<figure>
  <video controls>
    <source src="https://cdn-uploads.huggingface.co/production/uploads/5f17f0a0925b9863e28ad517/jmYCdqYh32iwCgxM9p0Ig.mp4" type="video/mp4">
  </video>  
  <figcaption>
    This video demonstrates the use of
    <a href="https://huggingface.co/spaces/Lightricks/ltx-video-distilled">Lightricks/ltx-video-distilled</a> and
    <a href="https://huggingface.co/spaces/ResembleAI/Chatterbox">ResembleAI/Chatterbox</a> in Claude Code to generate a video with audio.
  </figcaption>
</figure>
