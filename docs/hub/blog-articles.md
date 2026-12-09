# Blog Articles

Blog Articles let you publish long-form content directly on the Hub — model releases, research updates, tutorials, and announcements — and share them with the broader community. Articles can be published under your personal namespace or under an [organization](./organizations) you belong to.

## Who Can Publish Blog Articles

To publish under **your personal namespace**, you need a confirmed email and must satisfy at least one of the following:

- You have had an active [PRO](./pro) subscription for at least 60 continuous days.
- You are a member of a [Team or Enterprise](https://huggingface.co/enterprise) organization (with `write` or `admin` role in that organization).

If you qualify through PRO, personal blog publishing unlocks 60 days after your PRO subscription started. Until then, clicking **New Article** shows the date when publishing unlocks. If your PRO subscription is set to end before that date, publishing does not unlock. Membership in a Team or Enterprise organization (with `write` or `admin` role) lets you publish right away, with no waiting period.

Managed users (users provisioned through Enterprise IdP) cannot publish under their personal namespace.

To publish under an **organization namespace**, both must hold:

- The organization is on the [Team or Enterprise](https://huggingface.co/enterprise) plan.
- You have the `contributor`, `write`, or `admin` role in that organization, or the `contributor` or `write` role in one of its [Resource Groups](./security-resource-groups). See [Blog Articles for Organizations](./enterprise-blog-articles#permissions) for details, and [Access Control in Organizations](./organizations-security) for more on roles.

See [Blog Articles for Organizations](./enterprise-blog-articles) for organization-specific details.

## Creating a Blog Article

Go to [huggingface.co/new-blog](https://huggingface.co/new-blog) to start a new article. You can write in Markdown, embed media, and reference models, datasets, and Spaces hosted on the Hub.

When creating the article, pick the namespace it should be published under from the dropdown:

- **Your username** — the article appears on your user profile.
- **An organization** — the article appears on that organization's profile page.

<div class="flex justify-center">
<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/blog-creation-editor.png"/>
<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/blog-creation-editor-dark.png"/>
</div>

## Content Guidelines

Published articles should fall into one of two categories:

- **Explore an AI science or engineering concept.** For example, [Uncensor any LLM with abliteration](https://huggingface.co/blog/mlabonne/abliteration) and [KV Caching Explained: Optimizing Transformer Inference Efficiency](https://huggingface.co/blog/not-lain/kv-caching).
- **Announce the release of an open source artifact**, such as a model, dataset, or tool. For example, [Welcome NVIDIA Cosmos 3](https://huggingface.co/blog/nvidia/cosmos-3-for-physical-ai) and [OlmoEarth v1.1](https://huggingface.co/blog/allenai/olmoearth-v1-1).

We are looking for high-quality, long, technical, original blog posts on machine learning. Low-quality, non-technical, non-original, and LLM-generated blog posts will be hidden from the blog main page. Avoid advertising paid solutions in your posts.

All blogs are subject to our [content policy](https://huggingface.co/content-policy). We reserve the right to take down any article that doesn't fully comply with the policy, as well as remove access to the feature entirely for its authors.

## Editing an Article

- Articles published under a user namespace can be edited by the original author and any coauthors listed on the article.
- Articles published under an organization namespace can be edited by organization members with the `write` or `admin` role, and by `contributor` members listed as authors. If the article is assigned to a Resource Group, the member's role in that Resource Group applies instead of their organization role. Organization admins can always edit.

## Linking to Models and Datasets

When a blog article mentions a model or dataset, and the article's author (user or organization) is the same as the repo's owner, the article will automatically appear in the sidebar of that model or dataset page under **"Article(s) mentioning [repo-id]"**. Up to three of the most recent matching articles are shown.

<div class="flex justify-center">
<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/blog-articles-mentioning-sidebar.png"/>
<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/blog-articles-mentioning-sidebar-dark.png"/>
</div>

This makes it easy for visitors to discover related write-ups, release announcements, and research notes alongside the repository itself.

If the article references a [Collection](./collections), every model and dataset in that collection is treated as linked — the article will surface on each member repo's page (subject to the same ownership rule).
