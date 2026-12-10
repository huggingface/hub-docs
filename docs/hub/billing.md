# Billing

At Hugging Face, we build a collaboration platform for the ML community (i.e., the Hub) and monetize by providing advanced features and simple access to compute for AI.

Any feedback or support request related to billing is welcome at billing@huggingface.co

## Team and Enterprise subscriptions

We offer advanced security and compliance features for organizations through our Team or Enterprise plans, which include [Single Sign-On](./enterprise-sso), [Advanced Access Control](./enterprise-resource-groups) for repositories, control over your data location, higher [storage capacity](./storage-limits) for public and private repositories, and more.

Team and Enterprise plans are billed like a typical subscription. They renew automatically, but you can choose to cancel at any time in the organization's billing settings.

You can pay for a Team subscription with a credit card or your AWS or Google Cloud account, or upgrade to Enterprise via an annual contract.

Upon renewal, the number of seats in your subscription will be updated to match the number of members of your organization.
Private repository storage above the [included storage](./storage-limits) will be billed along with your subscription renewal.


<div class="flex justify-center">
	<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/billing/enterprise-sub-light.png"/>
	<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/billing/enterprise-sub-dark.png"/>
</div>

## PRO subscription

The PRO subscription unlocks essential features for serious users, including:

- Higher [storage capacity](./storage-limits) for public and private repositories
- Higher bandwidth and API [rate limits](./rate-limits)
- Included monthly compute credits, usable across all Hugging Face compute services: [Inference Providers](/docs/inference-providers/), [Inference Endpoints](https://huggingface.co/docs/inference-endpoints), [Spaces](./spaces-overview) upgraded hardware, and [Jobs](./jobs-overview)
- Higher tier for ZeroGPU Spaces usage, and pay-as-you-go quota extension
- Ability to create Gradio and Docker Spaces running on compute, host up to 10 ZeroGPU Spaces, and use Dev Mode
- Ability to publish Social Posts and Community Blogs
- Leverage the [Data Studio](./data-studio) on private datasets

View the full list of benefits at https://huggingface.co/pro then subscribe over at https://huggingface.co/subscribe/pro

Similarly to the Team & Enterprise subscriptions, PRO subscriptions are billed like a typical subscription. The subscription renews automatically for you. You can choose to cancel the subscription at anytime in your billing settings: https://huggingface.co/settings/billing

You can only pay for the PRO subscription with a credit card. The subscription is billed separately from any pay-as-you-go compute usage.
Private repository storage above the [included storage](./storage-limits) will be billed along with your subscription renewal.

Note: PRO benefits are also included in the [Enterprise subscription](https://huggingface.co/enterprise).

## Pay-as-you-go private storage 

Above the included 1TB (or 1TB per seat) of private storage in PRO, Team, and Enterprise, additional private storage is billed in 1TB increments, at a base price of **$18/TB/month**. 

Overage is charged to your payment method in Pay-as-you-go mode.

Additional discounts are available for large-scale volumes through our account executives.
See the full pricing tiers at [huggingface.co/pricing](https://huggingface.co/pricing#storage).


## Compute Services on the Hub

We also directly provide compute services with [Spaces](./spaces), [Inference Endpoints](https://huggingface.co/docs/inference-endpoints/index) and [Inference Providers](https://huggingface.co/docs/inference-providers/index).

While several of our compute services have a free tier, users and organizations can pay to access more powerful hardware accelerators.

The billing for our compute services is usage-based, meaning you only pay for what you use. You can monitor your usage at any time from your billing dashboard, located in your user's or organization's settings menu.

<div class="flex justify-center">
	<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/billing/billing-dashboard-light.png"/>
	<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/billing/billing-dashboard-dark.png"/>
</div>

Compute services usage is billed separately from PRO and Team / Enterprise subscriptions (and potential private storage).
Invoices for compute services are edited at the beginning of each month.

## Available payment methods

Hugging Face uses [Stripe](https://stripe.com) to securely process your payment information.

Hugging Face compute services are paid by credit card. You can add a credit card to your account from your billing settings.

Organizations can alternatively be billed through a [cloud marketplace](#cloud-providers-partnerships) subscription, so that Hugging Face usage appears on their AWS or Google Cloud bill.

<div class="flex justify-center">
	<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/billing/payment-method-light.png"/>
	<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/billing/payment-method-dark.png"/>
</div>

## Cloud providers partnerships

We partner with cloud providers like [AWS](https://huggingface.co/blog/aws-partnership), [Azure](https://huggingface.co/blog/hugging-face-endpoints-on-azure),
and [Google Cloud](https://huggingface.co/blog/llama31-on-vertex-ai) to make it easy for customers to use Hugging Face directly in their cloud of choice.
These solutions and usage are billed directly by the cloud provider. Ultimately, we want people to have great options for using Hugging Face wherever they
build ML-powered products.

You also have the option to link your Hugging Face organization to your cloud provider account through a cloud marketplace. Hugging Face compute service usage is then included in your cloud provider bill instead of being charged to a credit card.

Two marketplaces are supported:

* **AWS Marketplace** — subscribe from the [Hugging Face Platform listing](https://aws.amazon.com/marketplace/pp/prodview-n6vsyhdjkfng2) to link your AWS account. Read more in our [blog post](https://huggingface.co/blog/aws-marketplace).
* **Google Cloud Marketplace** — subscribe from the [Hugging Face Hub listing](https://console.cloud.google.com/marketplace/product/huggingface-public/hugging-face-hub) to link your Google Cloud account.

In both cases, you start from the marketplace listing, then pick which of your Hugging Face organizations to link. Once linked, the organization's payment method appears in its billing settings, showing the linked cloud account and the current subscription status.

A cloud marketplace subscription must be approved by the Hugging Face team before paid usage starts being billed through it. Until the subscription is active and approved, the organization's billing settings show it as pending, and usage keeps being billed to the organization's existing payment method. You will receive an email notification once the subscription is validated.

Once the subscription is approved, organizations that already have a credit card on file switch to cloud marketplace billing at the start of their next billing period. Organizations on the free tier with no credit card on file usually switch immediately, so their paid usage is billed through the cloud marketplace right away.

Cloud marketplace billing is available for organizations only, and replaces the credit card as the organization's payment method. Adding credits is not available while an organization is billed through a cloud marketplace: usage is metered and reported to your cloud provider instead. Linking and unlinking a cloud marketplace account is recorded in your organization's [audit logs](./audit-logs).

## Check and purchase credits from the CLI

You can check your credit balance or create a purchase link with the [`hf` CLI](/docs/huggingface_hub/package_reference/cli#hf-billing):

```bash
hf billing credits info              # add --namespace my-org for an organization
hf billing credits purchase-link 50  # nothing is charged until confirmed in a browser
```

In Python, use [`get_credits`](/docs/huggingface_hub/package_reference/hf_api#huggingface_hub.HfApi.get_credits) and [`create_credits_purchase_link`](/docs/huggingface_hub/package_reference/hf_api#huggingface_hub.HfApi.create_credits_purchase_link).

## Support FAQ 

**Q. Why do I need to add credits? What can I use them for?**

A. Credits let you use HF pay-as-you-go services:

- Jobs: run any workload on GPUs
- Inference Providers: call 250k+ models via API
- Inference Endpoints: dedicated deployments
- GPU Spaces: host on custom hardware
- ZeroGPU: extra quota beyond daily allowance
- Private Storage: extra storage for private repos

If you have a PRO, Team, or Enterprise subscription, the credits included with your subscription are credited every month and count towards the same services. They are applied automatically before any pay-as-you-go usage is billed.

**Q. What happens if I run out of credits?**

A. Once your balance reaches $0, paid compute services such as Jobs, paid Spaces hardware, and Inference Providers stop until credits are added. We recommend enabling automatic recharge to avoid service disruptions after credits are exhausted.

If automatic recharge is not enabled, you'll receive an email warning (sent to organization admins for organizations) when your credits are about to run out at your current usage, a few days before your balance reaches $0. The email shows your remaining balance and how long it is expected to last.

This doesn't apply to organizations billed through a [cloud marketplace](#cloud-providers-partnerships): their usage is metered to the cloud provider rather than drawn from credits, so they don't get low-credit warnings and their services don't stop at a $0 credit balance.

**Q. Do my credits expire?**

A. Yes. Purchased and granted credits have an expiry date, and any unused amount is removed from your balance when they expire. The credits included monthly with your PRO, Team, or Enterprise subscription are credited again each month instead.

The **Credits** card in your billing dashboard (in your user's or organization's settings) shows when your next balance is about to expire. If you have several balances, hover over the info icon next to the expiry date to see each purchased and granted balance along with its expiry date.

You'll also receive an email reminder (sent to organization admins for organizations) before your credits expire. If automatic recharge is enabled, keep in mind that expiring credits lower your balance and can trigger a recharge on your payment method.

**Q. I'm having issues adding my card. What’s up?**

A. Please ensure the card supports 3D-secure authentication and is properly configured for recurring online payments. We do not yet support credit cards issued in India as we’re working on adding system compliance with the latest RBI directives. Until we add support for Indian credit cards, you can:
* Link an organization account to an AWS or Google Cloud account through a [cloud marketplace](#cloud-providers-partnerships) in order to access pay-as-you-go features (Endpoints, Spaces, AutoTrain). For AWS, see [Hugging Face Platform on the AWS Marketplace: Pay with your AWS Account](https://huggingface.co/blog/aws-marketplace)
* Use a credit card issued in another country

**Q. How can I add my tax ID or update the billing details?**

A. When adding or updating a card at https://huggingface.co/settings/billing/payment, check the **Additional invoicing information (optional)** box. You can then provide a **Business name** and **Invoicing details** (e.g. tax ID, PO number, or company registration number), which will appear on your invoices. If you need further help, email billing@huggingface.co.

**Q. I was just billed for the PRO/Team subscription a few days ago. Why did you charge me again?**

A. All subscriptions renew on the 1st of each month. We prorate the subscription charge if you sign up mid-month for your first month of Team or PRO.

**Q. I need copies of my past invoices, where can I find these?**

A. View and download all invoices here: https://huggingface.co/settings/billing/invoices. Invoices are also emailed.

**Q. I need to update my credit card in my account. What to do?**

A. Head to https://huggingface.co/settings/billing/payment and update your payment method at anytime. 

**Q. What happens if I delete my payment method?**

A. Deleting your payment method cancels your paid subscription (such as PRO or Team) and any public storage subscription. They stay active until the end of the current billing period. Before the payment method is deleted, a confirmation dialog shows which subscriptions will be canceled and when they end. Adding a new card afterwards does not restore your subscription on its own: once a new card is on file, you can click **Resubscribe** on the payment page at https://huggingface.co/settings/billing/payment before the end of the billing period.


**Subscriptions**

**Q. I need to pause my PRO subscription for a bit, where can I do this?**

A. You can cancel your subscription at anytime here: https://huggingface.co/settings/billing/subscription. 
Drop us a line at billing@huggingface.co with your feedback.

**Q. My org has a Team or Enterprise subscription and I need to update the number of seats. How can I do this?**

A. The number of seats will automatically be adjusted at the time of the subscription renewal to reflect any increases in the number of members in the organization during the previous period. There’s no need to update the subscribed number of seats during the month or year as it’s a flat fee subscription.
