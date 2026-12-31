# Sign in with Hugging Face

You can use the HF OAuth / OpenID connect flow to create a **"Sign in with HF"** flow in any website or App.

This will allow users to sign in to your website or app using their HF account, by clicking a button similar to this one:

![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-xl-dark.svg)

After clicking this button your users will be presented with a permissions modal to authorize your app:

![](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-accept-application.png)

## Creating an oauth app

You can create your application in your [settings](https://huggingface.co/settings/applications/new):

<div class="flex justify-center">
	<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-create-application.png"/>
	<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-create-application-dark.png"/>
</div>

### Organization-owned OAuth apps

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise">Team & Enterprise</a> plans.

OAuth apps can also be owned by an organization instead of an individual account. This is useful for apps that your team maintains together, as they stay with the organization rather than depending on a single member's account.

Organization admins can create and manage organization-owned apps from the **OAuth Apps** section of the organization settings (`https://huggingface.co/organizations/<your-org>/settings/applications`). All admins of the organization can edit the app, rotate its client secret, or delete it. The app list shows which member created each app, and changes to the apps are recorded in the organization's [audit logs](./audit-logs#oauth-apps).

<div class="flex justify-center">
	<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-org-applications.png"/>
	<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-org-applications-dark.png"/>
</div>

The same page also lists the organization's [Token Exchange app](#token-exchange-for-organizations-rfc-8693), if one has been set up.

You can also transfer an existing OAuth app that you own to an organization you're an admin of, from the **Transfer to an organization** section of the app's settings page. The organization must be on a Team or Enterprise plan. After the transfer, the app is managed by all admins of the organization. Its client ID, client secret, and existing authorizations and tokens stay the same, so your website or app keeps working without changes. The transfer can't be undone from the settings page.

<div class="flex justify-center">
	<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-transfer-to-organization.png"/>
	<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-transfer-to-organization-dark.png"/>
</div>

### Public OAuth apps (no secret)

You can create or use OAuth apps without a client secret. This is useful for native apps, CLIs, or other contexts where keeping a secret is impractical.

- **At app creation**: When creating a new OAuth app, you can choose to create it without a secret.
- **After creation**: For an existing app, you can delete the client secret in the app settings. The app will then work as a public app.

Public apps authenticate using only the client ID (e.g. in device code or authorization code flows with PKCE). Apps that have a secret can still use the secret when needed (e.g. `Authorization: Basic` for token requests).

### Redirect URIs

The `redirect_uri` sent in an authorization request must exactly match one of the redirect URIs registered on your app.

Loopback redirect URIs are the one exception: for URIs using the `http` scheme on a loopback host (`localhost`, `127.0.0.1` or `[::1]`), any port is accepted at request time, as long as every other component matches a registered URI. This follows [RFC 8252 §7.3](https://datatracker.ietf.org/doc/html/rfc8252#section-7.3) / OAuth 2.1, and lets native apps, CLIs and MCP clients register a port-less URI such as `http://localhost/callback` and then listen on whatever ephemeral port the operating system assigns them (e.g. `http://localhost:49282/callback`).

A few things to keep in mind:

- The exception only applies to the `http` scheme. `https` and custom-scheme (e.g. `myapp://callback`) redirect URIs always require an exact match, port included.
- Loopback hosts are matched individually: a request for `http://localhost:49282/callback` does not match a registered `http://127.0.0.1/callback`. Register both if your app may use either.
- Only the port may differ. Path, query and userinfo must still match exactly.

### If you are hosting in Spaces

> [!TIP]
> If you host your app on Spaces, then the flow will be even easier to implement (and built-in to Gradio directly); Check our [Spaces OAuth guide](https://huggingface.co/docs/hub/spaces-oauth).

### Automated oauth app creation

Hugging Face supports CIMD aka [Client ID Metadata Documents](https://datatracker.ietf.org/doc/draft-ietf-oauth-client-id-metadata-document/), which allows you to create an oauth app for your website in an automated manner:

- Add an endpoint to your website `/.well-known/oauth-cimd` which returns the following JSON:

```json
{
  client_id:                  "[your website url]/.well-known/oauth-cimd",
  client_name:                "Your Website",
  redirect_uris:              ["[your website url]/oauth/callback/huggingface"],
  token_endpoint_auth_method: "none",
  logo_uri:                  "https://....", // optional
  client_uri:                 "[your website url]", // optional
}
```

- Use `"[your website url]/.well-known/oauth-cimd"` as client ID, and PCKE as auth mechanism

Native apps and MCP clients that receive the authorization code on a local port can list port-less loopback URIs in `redirect_uris`, e.g. `["http://localhost/callback", "http://127.0.0.1/callback"]` — see [Redirect URIs](#redirect-uris).

This is particularly useful for ephemeral environments or MCP clients. See an [implementation example](https://github.com/huggingface/chat-ui/pull/1978) in Hugging Chat.

#### Selectable consent scopes for MCP clients

When authenticating an MCP client through the OAuth / CIMD consent flow, any non-optional scopes requested by the client form the baseline grant—when the client omits `scope`, the default baseline is `openid profile read-mcp read-repos`. Rather than accepting a fixed bundle, users can choose which additional permission sections to grant directly on the consent screen:

- **Read access to repositories** (`read-repos`) — visible card included in the default baseline.
- **Create Repositories and Write Files** (`write-repos` + `contribute-repos`) — optional selectable section (`write-repos` grants file writes on existing repositories, while `contribute-repos` allows creating new repositories without granting `manage-repos` deletion permissions; `contribute-repos` alone can only write to repositories created by that OAuth app).
- **Run and manage Jobs and Sandboxes** (`jobs`) — optional selectable section.

Note that `inference-api` is no longer requested by default for MCP clients. The Hugging Face MCP Server automatically exposes tools matching the scopes granted during consent. Existing OAuth authorizations retain their previously granted scopes until re-consent; to change optional scope choices later, revoke the app under **Settings -> Connected Applications** (`/settings/applications`) and reconnect, or re-authorize with `prompt=consent`.

## Device code OAuth

Device code flow lets users authorize an app on one device (e.g. a CLI) by entering a short code on another device (e.g. a phone or browser). No redirect URI or browser on the device running the app is required.

![](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-device-first-step.png)

![](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-device-second-step.png)

### Testing with a sample script

You can test a device-code OAuth app with the following script. Replace `<Client ID>` with your app’s client ID. For **public apps** (no secret), the script works as-is. For **apps with a secret**, add an `Authorization: Basic` header (Base64 of `client_id:client_secret`) to both the device and token requests.

```sh
#!/bin/bash
CLIENT_ID="<Client ID>"

# Step 1: Get device code
RESPONSE=$(curl -s -X POST https://huggingface.co/oauth/device \
  -d "client_id=$CLIENT_ID")

DEVICE_CODE=$(echo $RESPONSE | jq -r '.device_code')
USER_CODE=$(echo $RESPONSE | jq -r '.user_code')
VERIFICATION_URI=$(echo $RESPONSE | jq -r '.verification_uri')

echo "Device Code: $DEVICE_CODE"
echo "User Code: $USER_CODE"
echo ""
echo "Open: ${VERIFICATION_URI}"
echo "Enter the user code: $USER_CODE"
echo ""
read -p "Press Enter after authorizing..."

# Step 3: Get token
curl -X POST https://huggingface.co/oauth/token \
  -d "grant_type=urn:ietf:params:oauth:grant-type:device_code" \
  -d "device_code=$DEVICE_CODE" \
  -d "client_id=$CLIENT_ID"
```

> [!NOTE]
> For OAuth apps that have a client secret, include an `Authorization: Basic` header (with Base64-encoded `client_id:client_secret`) on both the device code request and the token request.

## Token lifetimes and refresh tokens

- **Access tokens** expire after **8 hours** by default. You can configure the access token lifetime up to **30 days** in your OAuth app settings.
- **ID tokens** (returned when the `openid` scope is requested) expire after **1 hour**.
- **Refresh tokens** (issued in authorization code and device code flows) expire after **3 months** of inactivity.

When an access token expires, exchange the refresh token at `POST https://huggingface.co/oauth/token` with `grant_type=refresh_token`. Apps with a client secret must authenticate with an `Authorization: Basic` header (Base64 of `client_id:client_secret`) or pass `client_id` and `client_secret` in the body; public apps don't need a secret.

```sh
curl -X POST https://huggingface.co/oauth/token \
  -H "Authorization: Basic $(echo -n "$CLIENT_ID:$CLIENT_SECRET" | base64)" \
  -d "grant_type=refresh_token" \
  -d "refresh_token=$REFRESH_TOKEN"
```

- **Rotation & sliding expiration**: Each refresh returns a new `refresh_token`, invalidates the previous one, and resets the 3-month expiration window. As long as a refresh token is used at least once every 3 months, there is no fixed maximum lifetime (until the token or app authorization is revoked, or the app or user account is deleted or locked).
- **Narrowing scopes**: You can optionally pass a `scope` parameter containing a space-separated subset of the scopes originally granted to the refresh token.

## Revoking tokens

When a user signs out of your app or disconnects their Hugging Face account, you can invalidate the tokens you hold for them with the `POST https://huggingface.co/oauth/revoke` endpoint, as defined in [RFC 7009](https://datatracker.ietf.org/doc/html/rfc7009). The endpoint is also advertised as `revocation_endpoint` in the [OpenID metadata](https://huggingface.co/.well-known/openid-configuration).

Send the token as form data, with an optional `token_type_hint` (`access_token` or `refresh_token`). Authenticate the same way as for the token endpoint: apps with a secret use an `Authorization: Basic` header (Base64 of `client_id:client_secret`) or pass `client_id` and `client_secret` in the body; public apps only pass `client_id`.

```sh
curl -X POST https://huggingface.co/oauth/revoke \
  -H "Authorization: Basic $(echo -n "$CLIENT_ID:$CLIENT_SECRET" | base64)" \
  -d "token=$REFRESH_TOKEN" \
  -d "token_type_hint=refresh_token"
```

- Revoking a refresh token also revokes the access tokens issued with it. Revoking an access token also revokes its paired refresh token, if any, and the other access tokens issued with that refresh token.
- Only tokens issued to your app can be revoked. The user's other sessions and their authorization of your app are not affected.
- Expired access tokens are accepted, so you can still revoke the paired refresh token.
- The user is not notified by email.
- The endpoint returns `200` once your app is authenticated, even if the token is invalid, already revoked, or was issued to another app.

> [!TIP]
> To report a leaked token that you don't own, use [`POST /api/credentials/revoke`](./security-tokens#revoking-a-leaked-token) instead.

## Currently supported scopes

The currently supported scopes are:

- `openid`: Receive an ID token in addition to the access token.
- `profile`: Read the user's profile information (username, avatar, etc.)
- `email`: Read the user's email address.
- `read-billing`: Know whether the user has a payment method set up.
- `read-memberships`: Read which organizations the user belongs to, and their role in each of them. This does not grant access to the organizations' settings or resources.
- `read-repos`: Read the user's personal repos.
- `gated-repos`: Read the content of public gated repos the user has been granted access to. Unlike `read-repos`, this does not grant access to private repos.
- `request-gated-repos`: Request access to gated repos on behalf of the user. The user's profile is shared with the repo authors as part of the request, according to the repo's gating settings.
- `contribute-repos`: Create repositories and access those created by this app. Cannot access any other repositories unless additional permissions are granted.
- `write-repos`: Read and write the user's personal repos.
- `manage-repos`: Fully manage the user's personal repos, including creating and deleting them.
- `read-collections`: Read the user's personal collections.
- `write-collections`: Read and write the user's personal collections, including creating and deleting them.
- `inference-api`: Make inference requests to [Inference Providers](https://huggingface.co/docs/inference-providers/index) on behalf of the user.
- `read-endpoints`: View the user's [Inference Endpoints](https://huggingface.co/docs/inference-endpoints/index) and make inference requests to them on behalf of the user.
- `write-endpoints`: Manage the user's Inference Endpoints, including creating and deleting them. Includes `read-endpoints` access.
- `jobs`: Run and manage [Jobs](https://huggingface.co/docs/huggingface_hub/main/en/guides/jobs) and Sandboxes.
- `read-mcp`: Read experimental MCP settings for the user.
- `webhooks`: Manage [webhooks](https://huggingface.co/docs/huggingface_hub/main/en/guides/webhooks)
- `write-discussions`: Open discussions and Pull Requests on behalf of the user as well as interact with discussions (including reactions, posting/editing comments, closing discussions, ...). To open Pull Requests on private repos, you need to request the `read-repos` scope as well.

All other information is available in the [OpenID metadata](https://huggingface.co/.well-known/openid-configuration).

> [!WARNING]
> Please contact us if you need any extra scopes.

## Accessing organization resources

By default, the oauth app does not need to access organization resources.

But some scopes like `read-repos` or `read-billing` apply to organizations as well.

The user can select which organizations to grant access to when authorizing the app. If you require access to a specific organization, you can add `orgIds=ORG_ID` as a query parameter to the OAuth authorization URL. The organization ID is available in the `orgs[].sub` field of the userinfo response.

Organizations on a Team or Enterprise plan can [require admin approval](./security-oauth-apps) before an OAuth app accesses their resources. Until your app is approved, its tokens have no member rights in that organization, and the `userinfo` and `whoami` responses list `oauth-app-policy` in `securityRestrictions`. Users can request access from the consent screen.

## Syncing organization membership as groups

The userinfo response (`https://huggingface.co/oauth/userinfo`) includes a `groups` claim: the names of the organizations the user belongs to, as an array of strings.

```json
{
  "sub": "...",
  "preferred_username": "my-username",
  "groups": ["my-org", "another-org"],
  "orgs": [ ... ]
}
```

Many OIDC clients (e.g. Discourse, Grafana, Argo CD, Vault, Kubernetes) can sync group membership from a claim containing an array of strings, and are often configured with a `groups` claim. You can use it to map Hugging Face organizations to roles or groups in your app. For more details about each organization (ID, role, etc.), use the `orgs` field instead.

A few things to keep in mind:

- The `groups` claim is only returned by the userinfo endpoint, not in the ID token.
- It contains organization names, not IDs. If an organization is renamed, mappings that use its old name will stop matching.
- Resource groups are not included. For organizations on a paid plan, the user's resource groups and roles are listed in `orgs[].resourceGroups`.

## Branding

You are free to use your own design for the button. Below are some SVG images helpfully provided.

Check out [our badges](https://huggingface.co/datasets/huggingface/badges#sign-in-with-hugging-face) with explanations for integrating them in markdown or HTML.

[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-sm.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)
[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-sm-dark.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)

[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-md.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)
[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-md-dark.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)

[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-lg.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)
[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-lg-dark.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)

[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-xl.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)
[![Sign in with Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/sign-in-with-huggingface-xl-dark.svg)](https://huggingface.co/oauth/authorize?client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=openid%20profile&state=STATE)

## Token Exchange for Organizations (RFC 8693)

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise" target="_blank">Enterprise</a> plan.

Token Exchange allows organizations to programmatically issue access tokens for their members without requiring interactive user consent. This is particularly useful for building internal tools, automation pipelines, and enterprise integrations that need to access Hugging Face resources on behalf of organization members.

> [!TIP]
> If you only need keyless authentication from a CI/CD workflow (GitHub Actions, GitLab CI, CircleCI, …) — without per-member token issuance — see [Trusted Publishers](./trusted-publishers), which also uses `/oauth/token` but takes an OIDC `id_token` minted by your CI provider as the subject token (no Enterprise plan required, no client credentials).

This feature implements [RFC 8693 - OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693.html), a standard protocol for token exchange scenarios.

### Use cases

Token Exchange is designed for scenarios where your organization needs to:

- **Build internal platforms**: Create dashboards or portals that access Hugging Face resources on behalf of your team members, without requiring each user to manually authenticate.
- **Automate CI/CD pipelines**: Issue short-lived, scoped tokens for automated workflows that need to push models or datasets to organization repositories.
- **Integrate with enterprise identity systems**: Bridge your existing identity provider with Hugging Face by issuing tokens based on your internal user directory.
- **Implement custom access controls**: Build middleware that issues tokens with specific scopes based on your organization's internal policies.

### How it works

1. Your organization has an OAuth application bound to your organization with the `token-exchange` privilege.
2. Your backend service authenticates with this OAuth app using client credentials.
3. Your service requests an access token for a specific organization member (identified by email).
4. Hugging Face verifies the user is a member of your organization and issues a scoped token.
5. The issued token can only access resources within your organization's scope.

### Prerequisites

To use Token Exchange, you need an organization-bound OAuth application with the `token-exchange` privilege. Contact Hugging Face support to set up an eligible OAuth app for your organization.

Once configured, you will receive:
- A **Client ID** (e.g., `a1b2c3d4-e5f6-7890-abcd-ef1234567890`)
- A **Client Secret** (keep this secure!)

> [!WARNING]
> Organization administrators can manage the OAuth app after creation, including refreshing the client secret and configuring the token duration. The app is listed in the **OAuth Apps** section of your organization settings, and changes to it are recorded in the organization's [audit logs](./audit-logs#oauth-apps).

### Authentication

Token Exchange uses HTTP Basic Authentication with your OAuth app credentials. Create the authorization header by Base64-encoding your `client_id:client_secret`:

```bash
# Create the authorization header
export CLIENT_ID="your-client-id"
export CLIENT_SECRET="your-client-secret"
export AUTH_HEADER=$(echo -n "${CLIENT_ID}:${CLIENT_SECRET}" | base64)
```

### Issuing tokens by email

To issue an access token for an organization member using their email address:

```bash
curl -X POST "https://huggingface.co/oauth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Authorization: Basic ${AUTH_HEADER}" \
  -d "grant_type=urn:ietf:params:oauth:grant-type:token-exchange" \
  -d "subject_token=user@yourorg.com" \
  -d "subject_token_type=urn:huggingface:token-type:user-email"
```

### Response

A successful request returns an access token:

```json
{
  "access_token": "hf_oauth_...",
  "token_type": "bearer",
  "expires_in": 28800,
  "scope": "openid profile email read-repos",
  "id_token": "eyJhbGciOiJS...",
  "issued_token_type": "urn:ietf:params:oauth:token-type:access_token"
}
```

The `id_token` field is included when the `openid` scope is requested.

You can then use this token to make API requests on behalf of the user:

```bash
curl "https://huggingface.co/api/whoami-v2" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

### Scope control

By default, issued tokens inherit all scopes configured on the OAuth app. You can request specific scopes by adding the `scope` parameter. See [Currently supported scopes](#currently-supported-scopes) for available values.

The token's effective permissions are limited both by the requested scope and by the user's role within the organization.

```bash
curl -X POST "https://huggingface.co/oauth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Authorization: Basic ${AUTH_HEADER}" \
  -d "grant_type=urn:ietf:params:oauth:grant-type:token-exchange" \
  -d "subject_token=user@yourorg.com" \
  -d "subject_token_type=urn:huggingface:token-type:user-email" \
  -d "scope=openid profile"
```

> [!TIP]
> Follow the principle of least privilege: request only the scopes your application actually needs.

### Security considerations

Tokens issued via Token Exchange have built-in security restrictions:

- **Organization-scoped**: Tokens can only access resources within your organization (models, datasets, Spaces, and collections owned by the org). Outside the org, access is read-only and limited to: public collections from any user or organization, and public gated repos the user has been individually granted access to.
- **No personal access**: Tokens cannot access the user's personal private repositories or private repos from other organizations.
- **Short-lived**: Tokens expire after 8 hours by default. Organization administrators can configure the token duration (up to 30 days) in the OAuth app settings. No refresh tokens are provided.
- **Auditable**: All token exchanges are logged and visible in your organization's [audit logs](./audit-logs).

> [!WARNING]
> Protect your OAuth app credentials carefully. Anyone with access to your client secret can issue tokens for any member of your organization.

### Error responses

| Error | Description |
|-------|-------------|
| `invalid_client` | Client is not authorized to use token exchange, or the app is not bound to an organization |
| `invalid_grant` | User not found in the bound organization |
| `invalid_scope` | Requested scope is not valid |

### Reference

**Grant type:**
```
urn:ietf:params:oauth:grant-type:token-exchange
```

**Request parameter (`subject_token_type`):**

| Value | Description |
|-------|-------------|
| `urn:huggingface:token-type:user-email` | Identify the user by their email address |

**Response field (`issued_token_type`):**

| Value | Description |
|-------|-------------|
| `urn:ietf:params:oauth:token-type:access_token` | Indicates an access token was issued |

**Related documentation:**
- [RFC 8693 - OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693.html)
- [Audit Logs](./audit-logs)
