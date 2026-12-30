# User access tokens

## What are User Access Tokens?

User Access Tokens are the preferred way to authenticate an application or notebook to Hugging Face services. You can manage your access tokens in your [settings](https://huggingface.co/settings/tokens).

<div class="flex justify-center">
<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/User-Access-Token.png"/>
<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/User-Access-Token-dark.png"/>
</div>

Access tokens allow applications and notebooks to perform specific actions specified by the scope of the roles shown in the following:

- `fine-grained`: tokens with this role can be used to provide fine-grained access to specific resources, such as a specific model or models in a specific organization. This type of token is useful in production environments, as you can use your own token without sharing access to all your resources. To request access to [gated repositories](./models-gated) through the API, use a fine-grained token with the **Request access to gated repos** permission. `read` tokens can't be used to submit access requests.

- `read`: tokens with this role can only be used to provide read access to repositories you could read. That includes public and private repositories that you, or an organization you're a member of, own. Use this role if you only need to read content from the Hugging Face Hub (e.g. when downloading private models or doing inference).

- `write`: tokens with this role additionally grant write access to the repositories you have write access to. Use this token if you need to create or push content to a repository (e.g., when training a model or modifying a model card).

If you are a member of an organization with read/write/admin role, then your User Access Tokens will be able to read/write the resources according to the token permission (read/write) and organization membership (read/write/admin).

For repositories of your organizations, fine-grained permissions can be granted at three levels:

- **Organization-wide**: apply a permission (for example, read or write access to repository contents) across all repositories of the organization.
- **Per-resource group**: grant read or write access to every repository in the selected [Resource Groups](./security-resource-groups), including repositories added to them later. You can select the Resource Groups you belong to, and every Resource Group of the organizations you administer. For those repositories, these permissions replace the organization-wide ones. This section only appears when one of your organizations has Resource Groups.
- **Per-repository**: scope read or write access to specific repositories only. For the selected repositories, these permissions replace the organization-wide and resource group ones.

## How to manage User Access Tokens?

To create an access token, go to your settings, then click on the [Access Tokens tab](https://huggingface.co/settings/tokens). Click on the **New token** button to create a new User Access Token.

<div class="flex justify-center">
<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/new-token.png"/>
<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/new-token-dark.png"/>
</div>

Select a role and a name for your token and voilà - you're ready to go!

You can delete and refresh User Access Tokens by clicking on the **Manage** button.

<div class="flex justify-center">
<img class="block dark:hidden" width="350" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/delete-token.png"/>
<img class="hidden dark:block" width="350" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/delete-token-dark.png"/>
</div>

### Prefill the new token form with a link

You can link to [huggingface.co/settings/tokens/new](https://huggingface.co/settings/tokens/new) with query parameters that prefill the form. This is useful for docs, apps and agents that need someone to create a token with specific permissions: the person opening the link reviews the prefilled form and clicks **Create token**. Nothing is created until they do.

For example, [this link](https://huggingface.co/settings/tokens/new?tokenType=fineGrained&displayName=bucket-sync&repos=bucket:username/my-bucket&repoPermissions=repo.write) prefills a fine-grained token named `bucket-sync` with write access to a single bucket (the bucket needs to exist):

```
https://huggingface.co/settings/tokens/new?tokenType=fineGrained&displayName=bucket-sync&repos=bucket:username/my-bucket&repoPermissions=repo.write
```

And [this one](https://huggingface.co/settings/tokens/new?preset=inference&displayName=my-app) prefills a token from the **Inference** preset:

```
https://huggingface.co/settings/tokens/new?preset=inference&displayName=my-app
```

The supported parameters are:

| Parameter | Value | Description |
|---|---|---|
| `displayName` | Any text | Prefills the token name. |
| `tokenType` | `fineGrained` (default), `read` or `write` | The token type. |
| `preset` | `read-only`, `inference`, `write`, `ci-cd`, `full-access` or `custom` | Selects a fine-grained permission preset. With a preset other than `custom`, only `displayName`, `orgs` and `userScope` are applied on top of it; the permission parameters below are ignored. |
| `userScope` | `false` | With a preset and `orgs`, applies the preset to the organizations only, without any permission on your own account. |
| `ownUserPermissions` | A permission name, for example `repo.content.read` or `inference.serverless.write`. Repeatable. | Permissions on your own account and repositories. |
| `globalPermissions` | `discussion.write` or `post.write`. Repeatable. | Permissions to open discussions and write posts anywhere on the Hub. |
| `canReadGatedRepos` | `true` | Allows the token to read public gated repositories you have access to. |
| `orgs` | An organization name. Repeatable. | Organizations to grant permissions on. Organizations you're not a member of are ignored. |
| `orgPermissions` | A permission name, for example `repo.content.read` or `org.read`. Repeatable. | Permissions applied to every organization in `orgs`. |
| `repos` | `type:namespace/name`, where `type` is `model`, `dataset`, `space`, `bucket`, `kernel` or `container`. Repeatable, up to 100. | Repositories to scope the token to. Matching is case-insensitive, and repositories you can't access are silently left out. |
| `repoPermissions` | `repo.content.read`, `repo.access.read`, `discussion.write` or `repo.write`. Repeatable. | Permissions applied to every repository in `repos`. `repo.write` also checks `repo.content.read` and `repo.access.read`. Ignored if `repos` doesn't select any repository. |

Repeat a parameter to pass several values, for example `repos=model:username/model-a&repos=dataset:username/dataset-b`, and URL-encode values that contain special characters. Unknown permission names are ignored, but a malformed `repos` value (an unknown type, a missing `type:` prefix, or more than 100 values) makes the page fail to load. Without a `preset`, any permission, `orgs` or `repos` parameter selects the **Custom** preset.

## How to use User Access Tokens?

There are plenty of ways to use a User Access Token to access the Hugging Face Hub, granting you the flexibility you need to build awesome apps on top of it.

User Access Tokens can be:

- used **in place of a password** to access the Hugging Face Hub with git or with basic authentication.
- passed as a **bearer token** when calling [Inference Providers](https://huggingface.co/docs/inference-providers).
- used in the Hugging Face Python libraries, such as `transformers` or `datasets`:

```python
from transformers import AutoModel

access_token = "hf_..."

model = AutoModel.from_pretrained("private/model", token=access_token)
```

> [!WARNING]
> Try not to leak your token! Though you can always rotate it, anyone will be able to read or write your private repos in the meantime which is 💩 See [Revoking a leaked token](#revoking-a-leaked-token) if a token has been exposed.

### Best practices

We recommend you create one access token per app or usage. For instance, you could have a separate token for:

- A local machine.
- A Colab notebook.
- An awesome custom inference server.

This way, you can invalidate one token without impacting your other usages.

We also recommend using only fine-grained tokens for production usage. The impact, if leaked, will be reduced, and they can be shared among your organization without impacting your account.

For example, if your production application needs read access to a gated model, a member of your organization can request access to the model and then create a fine-grained token with read access to that model. This token can then be used in your production application without giving it access to all your private models.

If the token is for an AI agent, consider giving the agent its own identity instead. See [Agents on the Hub](./agents-on-the-hub).

### For CI/CD pipelines

If you only need access from a CI/CD workflow (GitHub Actions, GitLab CI, CircleCI, …), you can avoid storing an access token as a CI secret entirely. See [Trusted Publishers](./trusted-publishers), which exchanges your CI provider's OpenID Connect (OIDC) identity token for a short-lived Hub token at the start of each run — either repo-scoped (to publish models, datasets, Spaces or kernels, or to pull them read-only) or user-scoped (to read gated repos you have access to and get your account's rate limits).

### For Enterprise organizations

If your organization needs to programmatically issue tokens for members without requiring each user to create their own token, see [OAuth Token Exchange](./oauth#token-exchange-for-organizations-rfc-8693). This Enterprise plan feature is ideal for building internal platforms, CI/CD pipelines, or custom integrations that need to access Hugging Face resources on behalf of organization members.

## Expiration of unused tokens

Access tokens that haven't been used for a year expire automatically, to limit the risk of forgotten tokens. Each use of a token resets this one-year countdown.

You'll get an email 30 days before a token expires, and the token will show an **Expires** badge in your [Access Tokens settings](https://huggingface.co/settings/tokens). To keep it, use it before that date.

Expired tokens show an **Invalidated** badge and stop working. You can refresh them at any time to get a new value, which you'll then need to update wherever the token is used.

## Revoking a leaked token

If one of your own tokens has leaked, delete or refresh it from the [Access Tokens tab](https://huggingface.co/settings/tokens) of your settings.

If you have found somebody else's Hugging Face access token or OAuth token you can invalidate it with the [`POST /api/credentials/revoke`](https://huggingface-openapi.hf.space/#tag/tokens/POST/api/credentials/revoke) endpoint. You don't need any rights over the account or organization that owns the token.

```bash
# LEAKED_HF_TOKEN should contain the raw token value to revoke
curl -X POST "https://huggingface.co/api/credentials/revoke" \
  -H "Content-Type: application/json" \
  -d "{\"credentials\": [\"${LEAKED_HF_TOKEN}\"]}"
```

You can pass several token values in the `credentials` array in a single call, which is convenient for secret-scanning pipelines that report findings in batches.

You can also revoke tokens with the `hf` CLI or the `huggingface_hub` Python library. Neither sends your own token with the request:

```bash
hf auth revoke hf_xxxx hf_yyyy
```

```python
from huggingface_hub import revoke_tokens

revoke_tokens(["hf_xxxx", "hf_yyyy"])
```

Every submitted token that matches an existing one is invalidated immediately and stops working everywhere — unlike [organization-level revocation](./enterprise-tokens-management#revoking-via-api), which only cuts off the token's access to a single organization. The owner of the token is notified by email and needs to create a new token to restore access.

The endpoint also accepts OAuth tokens issued through [Sign-In with HF](./oauth): both access tokens (`hf_oauth_...`) and refresh tokens. Each submitted OAuth token is revoked and stops working, and the user it was issued to is notified by email; they may need to sign in to the app again. Revoking a refresh token also revokes the access tokens issued with it. If you are the developer of the OAuth app and want to revoke your own users' tokens (for example, when they sign out), use the app's [`POST /oauth/revoke`](./oauth#revoking-tokens) endpoint instead, which doesn't send a leak notification email.

You can also revoke leaked [S3 credentials](./storage-buckets-s3). Pass each one in the same `credentials` array as an object with its access key ID and secret access key:

```bash
curl -X POST "https://huggingface.co/api/credentials/revoke" \
  -H "Content-Type: application/json" \
  -d "{\"credentials\": [{\"accessKeyId\": \"${LEAKED_ACCESS_KEY_ID}\", \"secretAccessKey\": \"${LEAKED_SECRET_ACCESS_KEY}\"}]}"
```

A valid S3 credential is deleted and the access token it was generated from is invalidated. When you revoke a raw token, the S3 credentials generated from it are deleted too.

The endpoint always responds with `202 Accepted`, whether or not any of the tokens you submitted existed, so its response cannot be used to probe whether a token is valid. Submitting the same token again is harmless: repeat calls do nothing and the owner is only notified once.

> [!TIP]
> To avoid leaking token values in shell history or logs, pass them via environment variables or files, and avoid pasting raw tokens directly into command lines.

## Tokens in organizations with token management policies

Organizations on Team and Enterprise plans can enforce token policies that affect how your tokens work when accessing that organization's resources.

### When your token requires approval (Team & Enterprise organizations)

When you create a fine-grained token scoped to an organization that requires administrator approval, the token enters a **Pending** state automatically. This includes tokens scoped to the organization's repositories or Resource Groups. It cannot access that organization's resources until an administrator approves it. You will receive an email notification when your token is approved or denied.

Editing an approved token sends it back to **Pending** when you add permissions, repositories, or Resource Groups of that organization.

You can check status from your token list page, a pending token shows an orange hourglass icon next to its permissions badge, and a denied or revoked token shows a red exclamation icon. A red error banner also appears on the token's edit page if your token was denied or revoked.

> [!NOTE]
> If you are an administrator of the organization, fine-grained tokens you create scoped to that organization are automatically approved — no review step is required.

### When your token is denied (Team & Enterprise organizations)

If your token is denied, you will receive an email notification. The token remains in your account and can still be used for resources outside the organization. A denied token can later be approved by an administrator, restoring access without you needing to create a new token.

When attempting to use a denied token against organization resources, you will receive a `403` error.

### When your token is revoked (Enterprise organizations)

Revocation is permanent. Unlike denial, a revoked token cannot be reinstated. If your token has been revoked, you must delete it and create a new one. If the organization requires administrator approval, the new token will start in a pending state.

When attempting to use a revoked token against organization resources, you will receive a `403` error with the message: _"Your token has been revoked by the organization administrator, you can no longer access organization resources. Please contact them for more information."_

Revocation only affects the organization that revoked it. The token continues to work normally for all other resources it is scoped to.

### When your organization only allows fine-grained tokens (Team & Enterprise organizations)

If your organization has set a policy requiring fine-grained tokens, read/write tokens will be rejected with a `403` error when used against that organization's resources.

If the organization exempts existing read/write tokens, read/write tokens you created before the exemption was enabled keep working, even after you refresh them. Read/write tokens created afterwards are rejected. See [Exempting Existing Read/Write Tokens](./enterprise-tokens-management#exempting-existing-readwrite-tokens).

### When your organization requires repository-scoped tokens (Enterprise organizations)

If your organization requires repository-scoped tokens, your fine-grained tokens can't have repository permissions on the whole organization. Select specific repositories under **Repositories permissions**, or Resource Groups under **Resource groups permissions**, instead. Existing tokens with organization-wide repository permissions are rejected with a `403` error on that organization's resources. See [Require Repository-Scoped Tokens](./enterprise-tokens-management#require-repository-scoped-tokens).
