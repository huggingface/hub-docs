# Tokens Management

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise">Team & Enterprise</a> plans.

Tokens Management enables organization administrators to oversee access tokens within their organization, ensuring secure access to organization resources.

> [!NOTE]
> For the member experience when token management policies are in effect — including how to check token status, what errors to expect, and how denial and revocation affect a token — see [Tokens in organizations with token management policies](./security-tokens#tokens-in-organizations-with-token-management-policies).

## Viewing and Managing Access Tokens

The token listing feature displays all access tokens within your organization. Administrators can:

- Monitor token usage and identify or prevent potential security risks:
  - Unauthorized access to private resources ("leaks")
  - Overly broad access scopes
  - Suboptimal token hygiene (e.g., tokens that have not been rotated in a long time)
- Identify inactive or unused tokens

<div class="flex justify-center">
    <img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-list.png" />
    <img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-list-dark.png" />
</div>

Fine-grained tokens display their specific permissions:

<div class="flex justify-center">
    <img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-detail.png" />
    <img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-detail-dark.png" />
</div>

Revoked tokens are hidden from the listing by default. Use the **Show revoked tokens** toggle above the list to include them in the view.

A **REVOKED** status badge is shown for any revoked token regardless of the organization's token policy. **PENDING**, **APPROVED**, and **DENIED** badges only appear in organizations with the "Require administrator approval" policy enabled, as those states are only created by the approval flow. An **EXEMPT** badge marks read/write tokens exempted from the policy with [Only enforce restrictions for newly created tokens](#exempting-existing-readwrite-tokens).

## Token Policy

Team & Enterprise organization administrators can enforce the following policies:

| **Policy**                                        | **Unscoped (Read/Write) Access Tokens** | **Fine-Grained Tokens**                                     |
| ------------------------------------------------- | --------------------------------------- | ----------------------------------------------------------- |
| **Allow access via User Access Tokens (default)** | Authorized                              | Authorized                                                  |
| **Only access via fine-grained tokens**           | Unauthorized                            | Authorized                                                  |
| **Require administrator approval**                | Unauthorized                            | Unauthorized without an approval (except for admin-created) |
| **Require repository-scoped tokens**              | Unauthorized                            | Unauthorized with repository permissions on the whole org   |

<div class="flex justify-center">
    <img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-policy-repo-scope.png" alt="Token policy settings with Only access via fine-grained tokens selected and Require repository-scoped tokens checked" />
    <img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-policy-repo-scope-dark.png" alt="Token policy settings with Only access via fine-grained tokens selected and Require repository-scoped tokens checked" />
</div>

### Exempting Existing Read/Write Tokens

With "Only access via fine-grained tokens" selected, administrators can also check **Only enforce restrictions for newly created tokens**. Members' existing read/write tokens then keep working on organization resources, so members can migrate to fine-grained tokens at their own pace.

- Only read/write tokens created before the option was enabled are exempt. Read/write tokens created afterwards are rejected, and fine-grained tokens always follow the policy (including "Require administrator approval" and "Require repository-scoped tokens").
- Exempt tokens stay exempt when they are refreshed.
- Exempt tokens can still be [revoked](#revoking-tokens).
- Disabling the option makes the policy apply to all read/write tokens again. Re-enabling it later only exempts tokens created before it was re-enabled.

Exempt tokens are shown with an **EXEMPT** status badge in the token listing.

### Require Repository-Scoped Tokens

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise">Enterprise</a> plan and above.

With "Only access via fine-grained tokens" selected, administrators can also check **Require repository-scoped tokens**. Member tokens then can't hold repository permissions (like reading contents or opening PRs) on the whole organization: members select specific repositories under **Repositories permissions**, or [Resource Groups](./security-resource-groups) under **Resource groups permissions**, instead. Org permissions that don't act on repositories, like Inference Providers calls or org settings, keep working.

- Tokens with organization-wide repository permissions can't be created, and existing ones receive a `403` error on organization resources: _"Due to the organization token policy, your token can't have repository permissions on the whole organization. Scope it to specific repositories instead."_
- If "Require administrator approval" is also enabled, these tokens can't be approved until their owner scopes them to specific repositories.
- Service account tokens are exempt.

## Reviewing Token Authorization

When token policy is set to "Require administrator approval", organization administrators can review details of all fine-grained tokens accessing organization-owned resources and approve or deny access. When a new token enters the pending state, up to 50 organization administrators with confirmed email addresses receive a notification with a direct link to the token review page. No notification is sent when a token is auto-approved (e.g., because the creator is an org admin).

- **Pending** tokens are awaiting an administrator decision
- **Approved** tokens have been authorized and are active
- **Denied** tokens have been blocked from accessing organization resources

Tokens scoped to the organization's repositories or [Resource Groups](./security-resource-groups) go through the same review, and their detail page lists those repositories and Resource Groups with the permissions requested. If the owner of an approved token adds permissions, repositories, or Resource Groups of the organization, the token goes back to **Pending**.

When a token is approved or denied, the token owner receives an email notification.

Denial is not permanent: a denied token can later be approved by an administrator, restoring its access. Likewise, an already-approved token can be denied at any time, which removes its approval-based access immediately.

> [!NOTE]
> Token names are only visible to administrators when the "Require administrator approval" policy is enabled.

### What Members See When Blocked

Members whose tokens are pending or denied receive a `403` error when accessing organization resources: _"Due to the organization token policy, your token needs to be approved by the organization before you can access this resource."_

The error message is the same for both pending and denied states. To see the status, members can navigate to the individual token's edit page. The organization administrator token management settings page shows status badges for all member tokens.

<div class="flex justify-center">
    <img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-review.png" />
    <img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/tokens-management-review-dark.png" />
</div>

## Deny vs. Revoke

Administrators have two ways to remove a token's access to an organization:

| **Aspect**          | **Deny**                                   | **Revoke**                                                    |
| ------------------- | ------------------------------------------ | ------------------------------------------------------------- |
| **Plan**            | Team & Enterprise                          | Enterprise plan and above                                     |
| **Scope**           | Operates within the approval workflow      | Independent of the token policy                               |
| **Effect**          | Blocks or removes approval-based access    | Forcefully removes access regardless of policy or token state |
| **Reversible?**     | Yes — a denied token can later be approved | No — revoked status persists even if the policy changes       |
| **Token elsewhere** | No effect outside the org                  | No effect outside the org                                     |

Use **deny** when managing access within the approval workflow (the token transitions to a `denied` state and can be re-approved later). Use **revoke** when you need to permanently cut off a token's access to the organization.

## Listing Tokens via API

The token listing shown in the settings UI is also available programmatically:

```bash
# ORG_NAME should be your organization name and ADMIN_HF_TOKEN an admin's access token
curl -H "Authorization: Bearer ${ADMIN_HF_TOKEN}" \
  "https://huggingface.co/api/organizations/${ORG_NAME}/settings/tokens"
```

The response is an array of member access tokens. See the OpenAPI reference for the full schema: <a href="https://huggingface.co/spaces/huggingface/openapi#tag/orgs/GET/api/organizations/%7Bname%7D/settings/tokens" rel="nofollow">GET /api/organizations/<name>/settings/tokens</a>

By default, revoked tokens are hidden; pass `q=status:all` to include them, like the **Show revoked tokens** toggle in the UI. When existing read/write tokens are exempted from the policy, pass `q=status:exempt` to list only exempt tokens.

## Revoking Tokens

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise">Enterprise</a> plan and above.

Organization administrators can revoke any member's access token from the token detail page. Revocation is available regardless of whether the organization uses the "Require administrator approval" policy. A revoked token can no longer access the organization's resources, but continues to work elsewhere. The token owner receives an email notification upon revocation.

Revoked tokens remain revoked even if the organization's token policy is later changed or disabled. Revocation is permanent at the organization level — there is no un-revoke action. If a member needs access restored, they must delete the revoked token and create a new one. If the organization uses the "Require administrator approval" policy, the new token will start in the pending state and require admin approval.

Members whose tokens have been revoked receive a `403` error with the message: _"Your token has been revoked by the organization administrator, you can no longer access organization resources. Please contact them for more information."_ This message is shown regardless of whether the organization uses the "Require administrator approval" policy.

### Revoking via API

Administrators can also revoke a token programmatically using its token id. This is useful for automated workflows, where a token needs to be revoked immediately.

```bash
# ORG_NAME should be your organization name and ADMIN_HF_TOKEN an admin's access token
# TOKEN_ID is the 24-character id shown on the org token settings page (or returned by the tokens listing API)
curl -X POST "https://huggingface.co/api/organizations/${ORG_NAME}/settings/tokens/${TOKEN_ID}/revoke" \
  -H "Authorization: Bearer ${ADMIN_HF_TOKEN}"
```

An administrator cannot revoke their own token: a request whose token id matches the token used for authentication is rejected with a `403` error.

> [!NOTE]
> This endpoint only revokes the token's access to your organization; the token keeps working for its owner's other resources. To invalidate a leaked token everywhere, use [`POST /api/credentials/revoke`](./security-tokens#revoking-a-leaked-token) instead, which requires no authentication and accepts a batch of raw token values.

## Programmatic Token Issuance

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise">Enterprise</a> plan and above.

For organizations that need to programmatically issue access tokens for their members (e.g., for internal platforms, CI/CD pipelines, or custom integrations), see [OAuth Token Exchange](./oauth#token-exchange-for-organizations-rfc-8693). This Enterprise plan feature allows your backend services to issue scoped tokens for organization members without requiring interactive user consent.

## Service Accounts

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise">Enterprise</a> plan and above.

For automated access that is owned by the organization rather than an individual member, administrators can create [Service Accounts](./enterprise-service-accounts) and issue fine-grained tokens scoped to your organization's resources.
