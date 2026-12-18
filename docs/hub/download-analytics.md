# Download Analytics

Download Analytics gives organizations a bandwidth-level view of their Hugging Face usage: how much data is being downloaded and by whom.

<div class="flex justify-center" style="max-width: 750px">
  <img
    class="block dark:hidden m-0!"
    src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/enterprise/download-analytics.png"
    alt="screenshot of the organization Downloads settings page, showing daily egress usage and the per-member breakdown"
  />
  <img
    class="hidden dark:block m-0!"
    src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/enterprise/dark-download-analytics.png"
    alt="screenshot of the organization Downloads settings page, showing daily egress usage and the per-member breakdown"
  />
</div>

## Accessing Download Analytics

Organization admins can find Download Analytics on the organization's Downloads settings page, at `https://huggingface.co/organizations/[organizationIdentifier]/settings/downloads`. Individual users can see their own usage at `https://huggingface.co/settings/downloads`.

## Egress overview

The page shows a daily egress (download bandwidth) graph, along with your total over the last 30 days compared against your plan's included egress allowance. Only traffic that passes through the Hugging Face CDN is counted.

Your egress allowance counts downloaded bytes. Separate [Hub rate limits](./rate-limits) cap how many requests you can make in a five-minute window, including API calls and requests to resolve files.

## Per-member breakdown

For each member of the organization, the breakdown shows:

- Total data downloaded, in bytes
- Date of their last download

This gives admins a quick way to see who is driving bandwidth usage across the organization, at a glance.

## Scope of the data

Download Analytics reports total bandwidth per member; it does not record which specific repositories, revisions, or files were downloaded.

If you publish your own models or datasets and want per-repository download counts for those repos, see [Publisher Analytics](./publisher-analytics).

For a global view of download traffic across the Hub, see the [live CDN map](https://hf.co/cdn).

## Data availability and retention

CDN usage metering is retained for 90 days.
