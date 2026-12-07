# Spaces Custom Domain


> [!WARNING]
> This feature is part of <a href="https://huggingface.co/pro">PRO</a> or <a href="https://huggingface.co/enterprise">Team & Enterprise</a> plans.

## Getting started with a Custom Domain

Spaces Custom Domain allows you to host your Space on a custom domain or subdomain of your choosing: `yourdomain.com` or `sub.yourdomain.io`. The custom domain must be a valid DNS name.

> [!NOTE]
> Custom domains require your Space to have **public** or **protected** visibility. They are not supported on private Spaces.

<div class="flex justify-center">
    <img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/custom-domain-feature_light.png"/>
    <img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/custom-domain-feature_dark.png"/>
</div>

### Setting up your domain

You can submit a custom domain in the settings of your Space, under "Custom Domain". For a subdomain such as `www.example.com`, add a CNAME record pointing it to `hf.space`.

<div class="flex justify-center">
    <img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/custom-domain-dns_light.png"/>
    <img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/custom-domain-dns_dark.png"/>
</div>

#### Host your Space at the root-level

To serve your Space at `https://example.com`, enter `example.com` under **Custom Domain** in your Space settings. Then choose one of the following options at your DNS provider.

##### Option 1. Point the root domain to `hf.space`

Use an `ALIAS` record (called `ANAME` by some DNS providers) or CNAME flattening at the root (also called the zone apex). Your DNS provider looks up `hf.space` and returns its current IP addresses, so the record follows address changes automatically.

| DNS provider | Record to create for `example.com` |
| --- | --- |
| [Cloudflare](https://developers.cloudflare.com/dns/cname-flattening/) | Create a `CNAME` at `@` pointing to `hf.space` and select **DNS only**. Cloudflare flattens the root CNAME. |
| [DNSimple](https://support.dnsimple.com/articles/alias-record/) | Create an `ALIAS` at the root pointing to `hf.space`. |
| [Namecheap](https://www.namecheap.com/support/knowledgebase/article.aspx/10128/2237/how-to-create-an-alias-record/) | Create an `ALIAS` at `@` pointing to `hf.space`. Available on BasicDNS, FreeDNS, and PremiumDNS. |
| [Porkbun](https://kb.porkbun.com/article/85-how-to-connect-your-root-domain-when-your-web-host-wont-provide-an-ip-address) | Select **ALIAS - CNAME flattening**, leave **Host** blank, and enter `hf.space` as the answer. |
| [Google Cloud DNS](https://docs.cloud.google.com/dns/docs/records-overview#alias_records) | Create an `ALIAS` at the root pointing to `hf.space` using the gcloud CLI or API. This preview feature requires a public zone with DNSSEC disabled. |

##### Option 2. Set A records at the root

If your DNS provider cannot alias the root to an external hostname (AWS Route 53 for instance), set the root's A record to all three IPv4 addresses below. In this example, `@` represents `example.com`.

```dns
@  IN  A  44.218.40.212
@  IN  A  44.195.52.237
@  IN  A  44.223.168.227
```

> [!WARNING]
> These IP addresses can change over time. Run `dig +short hf.space A` to check the current values before setup. If they change later, update your A records to keep your Space reachable.

### Verifying your domain

After submission, the request will move to "pending" status:

<div class="flex justify-center">
    <img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/custom-domain-pending_light.png"/>
    <img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/custom-domain-pending_dark.png"/>
</div>

Once the DNS is properly configured, you'll see a "ready" status confirming the custom domain is active for your Space.

If the domain is still pending, [look up your subdomain's CNAME](https://toolbox.googleapps.com/apps/dig/#CNAME/) and check that its target is `hf.space`. For a root domain, [look up its A records](https://toolbox.googleapps.com/apps/dig/#A/) and compare the addresses with the current A records for `hf.space`.

## Removing a Custom Domain

Simply remove a custom domain by using the delete button to the right of "Custom Domain" in the settings of your Space. You can delete while the custom domain is pending or in ready state.
