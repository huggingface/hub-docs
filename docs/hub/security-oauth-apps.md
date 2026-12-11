# OAuth app access policy

> [!WARNING]
> This feature is part of the <a href="https://huggingface.co/enterprise">Team & Enterprise</a> plans.

By default, any OAuth app a member authorizes can access the organization's resources with that member's permissions. As an admin, you can restrict access to approved apps only.

With restrictions on:

- An OAuth token from an unapproved app has no member rights in the organization. It can still read the organization's public resources.
- Approval is per app. Once you approve an OAuth app, every member who selected the organization gets access, without authorizing the app again.
- Hugging Face apps and the organization's own apps, listed under [**Organization apps**](./oauth#organization-owned-oauth-apps), are always allowed.
- Spaces that use [OAuth](./spaces-oauth) need approval like any other app, even when the organization owns them, because any member with write access can turn OAuth on in a Space.

## Turning restrictions on or off

Only admins can change the policy. Other members see a notice on the tab instead.

1. Go to your organization's settings, then **OAuth Apps** (`https://huggingface.co/organizations/<your-org>/settings/applications`).
2. Open the **Access policy** tab.
3. Click **Restrict access**, then confirm.

<div class="flex justify-center">
	<img class="block dark:hidden" alt="Access policy tab of the organization OAuth Apps settings, with the Restrict access button" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-org-access-policy.png"/>
	<img class="hidden dark:block" alt="Access policy tab of the organization OAuth Apps settings, with the Restrict access button" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-org-access-policy-dark.png"/>
</div>

Unapproved apps lose access to the organization's resources on their next request. To turn restrictions off, click **Remove restrictions**. Existing approvals, denials, and pending requests are kept, so they apply again if you restrict access later.

## Requesting access to an OAuth app

When a member signs in to an OAuth app, the consent screen lists their organizations. Organizations that haven't approved the app are grayed out and unselected by default:

<div class="flex justify-center">
	<img class="block dark:hidden" alt="OAuth consent screen with an organization grayed out and a Request access button" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-consent-org-approval.png"/>
	<img class="hidden dark:block" alt="OAuth consent screen with an organization grayed out and a Request access button" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-consent-org-approval-dark.png"/>
</div>

Each grayed-out row shows the state of the app for that organization:

- **Request access**: nobody has requested the app yet. Clicking it sends a request, and the organization's admins receive an email with a link to review it.
- **Access request pending**: a request was sent, and no admin has decided yet.
- **Denied** (red cross icon): an admin denied the app.

As an admin, you see **Grant** instead, which approves the app for the whole organization right away.

The member can still select a grayed-out organization, and requesting access selects it automatically. Once you approve the app, it gets access to that organization without the member authorizing it again. External collaborators and service accounts can't request access.

## Reviewing requests

The **OAuth app requests** list on the **Access policy** tab shows every app members requested, newest first. Each entry shows the app's client ID, the permissions it requests, who requested it, who decided, and its status.

<div class="flex justify-center">
	<img class="block dark:hidden" alt="OAuth app requests list with Approve and Deny buttons" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-org-app-requests.png"/>
	<img class="hidden dark:block" alt="OAuth app requests list with Approve and Deny buttons" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/oauth-org-app-requests-dark.png"/>
</div>

For each request, you can:

- Click **Approve** to let the app access the organization. The member who requested it receives an email.
- Click **Deny** to block it. Denying an app doesn't revoke existing tokens. The app loses access to the organization's resources on its next request, and members keep their personal authorization.

Policy changes, requests, and decisions are recorded in the organization's [audit logs](./audit-logs#oauth-apps).
