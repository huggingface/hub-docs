# Hub API Endpoints

We have open endpoints that you can use to retrieve information from the Hub as well as perform certain actions such as creating model, dataset or Space repos. We offer a wrapper Python client, [`huggingface_hub`](https://github.com/huggingface/huggingface_hub), and a JS client, [`huggingface.js`](https://github.com/huggingface/huggingface.js), that allow easy access to these endpoints. We also provide [webhooks](./webhooks) to receive real-time incremental info about repos. Enjoy!

> [!NOTE]
> You can browse the Hub API in the [OpenAPI Playground](https://huggingface.co/spaces/huggingface/openapi). You can also access the OpenAPI specification directly at [https://huggingface.co/.well-known/openapi.json](https://huggingface.co/.well-known/openapi.json), or in Markdown version if you want to send it to your Agent: [https://huggingface.co/.well-known/openapi.md](https://huggingface.co/.well-known/openapi.md). Endpoints that are only available to organizations on specific paid plans are marked with a badge listing the required plans (and a "Requires plan" line in the Markdown version).

> [!NOTE]
> All API calls are subject to the HF-wide [Rate limits](./rate-limits). Upgrade your account if you need elevated, large-scale access.

<div class="flex justify-center">
<a href="https://huggingface.co/spaces/huggingface/openapi" target="_blank">
<img class="w-full object-contain" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/hub-api-playground.png"/>
</a>
</div>

## List repositories

You can list public model, dataset, and Space repositories without an access token. These examples use `limit=1` to return at most one result per request. Each response is a JSON array of repositories.

```bash
curl "https://huggingface.co/api/models?limit=1"
curl "https://huggingface.co/api/datasets?limit=1"
curl "https://huggingface.co/api/spaces?limit=1"
```

For more options in Python, see the Hub client's [model](https://huggingface.co/docs/huggingface_hub/package_reference/hf_api#huggingface_hub.HfApi.list_models), [dataset](https://huggingface.co/docs/huggingface_hub/package_reference/hf_api#huggingface_hub.HfApi.list_datasets), and [Space](https://huggingface.co/docs/huggingface_hub/package_reference/hf_api#huggingface_hub.HfApi.list_spaces) listing methods.
