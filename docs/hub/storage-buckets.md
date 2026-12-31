# Storage Buckets

Storage Buckets are a repo type on the Hugging Face Hub providing S3-like object storage, powered by the [Xet](./xet/index) storage backend. Unlike Git-based [repositories](./repositories) (models, datasets, Spaces), buckets are **non-versioned** and **mutable**, designed for use cases where you need simple, fast storage such as training checkpoints, logs, intermediate artifacts, or any large collection of files that doesn't need version control.

You can interact with buckets using the Hub web interface, the [`hf` CLI](https://huggingface.co/docs/huggingface_hub/guides/cli#hf-buckets), or the [Python API](https://huggingface.co/docs/huggingface_hub/guides/buckets).

> [!TIP]
> Buckets are available to all users and organizations. See [hf.co/storage](https://huggingface.co/storage) for pricing details.

> [!TIP]
> See the [Migration Guide](./storage-buckets-migration) for moving existing data into a bucket from local disk, another cloud, or the Hub, [Access Patterns](./storage-buckets-access) for how to reach bucket data from your tools (mount as a filesystem, `hf://` paths, volume mounts in Jobs/Spaces), the [S3-Compatible API](./storage-buckets-s3) for using existing S3 tooling (AWS CLI, boto3, s5cmd), and [Bucket Integrations](./storage-buckets-integrations) for libraries with built-in bucket support (such as datatrove, LeRobot and Trackio) and snippets for data libraries like pandas, Dask, and Spark.

## Buckets vs Repositories

The Hub offers two types of storage: Git-based **repositories** for versioned, collaborative work and **buckets** for fast, mutable object storage.

| Feature            | Repositories (Git-based)        | Storage Buckets                     |
| ------------------ | ------------------------------- | ----------------------------------- |
| Versioning         | Full Git history                | None (mutable, overwrite-in-place)  |
| Types              | Models, Datasets, Spaces        | Standalone bucket                   |
| Primary use case   | Publishing finished artifacts   | Working storage / intermediate data |
| Operations         | Hub API, Git push/pull          | S3-like `sync`, `cp`, `rm`          |
| Deduplication      | Xet chunk-level                 | Xet chunk-level                     |
| Pull Requests      | Yes                             | No                                  |
| Model/Dataset Cards| Yes                             | No (but plain README rendered)      |

Use **repositories** when you want version history, collaboration features (PRs, discussions), and library integrations. Use **buckets** when you need fast, mutable storage for data that changes frequently — files can be overwritten or deleted in place.

## Creating a Bucket

### From the Hub UI

1. Navigate to [huggingface.co/new-bucket](https://huggingface.co/new-bucket):

<!-- TODO: Screenshot of the bucket creation page showing name field, owner selector, and visibility toggle -->
<div class="flex justify-center">
<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/buckets/buckets-create.png"/>
<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/buckets/buckets-create-dark.png"/>
</div>

2. Specify the owner of the bucket: this can be either you or any of the organizations you're affiliated with.

3. Enter a bucket name.

4. Choose whether the bucket should be public or private.

5. Optionally, preselect [CDN pre-warming](#pre-warming-and-cdn) regions to cache your data closer to your compute from the start.

After creating the bucket, you should see the bucket page:

<!-- TODO: Screenshot of the empty bucket page right after creation -->
<div class="flex justify-center">
<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/buckets/buckets-empty.png"/>
<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/buckets/buckets-empty-dark.png"/>
</div>

### From the CLI

```bash
# Create a bucket under your namespace
hf buckets create my-bucket

# Create a private bucket
hf buckets create my-bucket --private

# Create a bucket under an organization
hf buckets create my-org/shared-bucket

# Create a bucket in a specific storage region (us or eu)
hf buckets create my-org/shared-bucket --region eu

# Create a bucket with a description
hf buckets create my-bucket --description "Training checkpoints"
```

### From Python

```python
from huggingface_hub import create_bucket

# Create a bucket under your namespace
create_bucket("my-bucket")

# Create a private bucket
create_bucket("my-bucket", private=True)

# Create a bucket under an organization
create_bucket("my-org/shared-bucket")

# Create a bucket in a specific storage region ("us" or "eu")
create_bucket("my-org/shared-bucket", region="eu")

# Create a bucket with a description
create_bucket("my-bucket", description="Training checkpoints")
```

Without `--region` (`region` in Python), new buckets use the namespace's default [storage region](./storage-regions) (US by default). Choosing `us` or `eu` requires a [Team or Enterprise](https://huggingface.co/enterprise) plan.

### Changing visibility and description

You can change a bucket's visibility or description after creation. Passing an empty description removes it:

```bash
# Make a bucket private
hf buckets settings username/my-bucket --private

# Make it public again
hf buckets settings username/my-bucket --public

# Set or remove the description
hf buckets settings username/my-bucket --description "Training checkpoints"
hf buckets settings username/my-bucket --description ""
```

```python
from huggingface_hub import update_bucket_settings

update_bucket_settings("username/my-bucket", private=True)
update_bucket_settings("username/my-bucket", private=False)
update_bucket_settings("username/my-bucket", description="Training checkpoints")
update_bucket_settings("username/my-bucket", description="")  # remove the description
```

For the full Python API reference including deleting, moving, and listing buckets, see the [`huggingface_hub` Buckets guide](https://huggingface.co/docs/huggingface_hub/guides/buckets).

## Browsing Buckets on the Hub

Every bucket has a page on the Hub where you can browse its contents, navigate directories, and view file details. Bucket pages are available at `https://huggingface.co/buckets/<owner>/<bucket-name>`.

<!-- TODO: Screenshot of a bucket file browser showing several files and folders with sizes and timestamps -->
<div class="flex justify-center">
<img class="block dark:hidden" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/buckets/buckets-file-browser.png"/>
<img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hub/buckets/buckets-file-browser-dark.png"/>
</div>

### README rendering

If a directory in your bucket contains a `README.md` file, the Hub renders it below the file list on that directory's page. This works both at the bucket root and inside any subdirectory — useful for documenting what a bucket contains, how data is organized, or how downstream tools should consume it.

### Listing from the CLI

You can also list bucket contents from the CLI:

```bash
# List files in a bucket (with human-readable sizes)
hf buckets list julien-c/my-training-bucket -h
                     Feb 17 14:46  art/
                     Feb 17 14:58  arxivqa/
                     Feb 17 15:02  arxivqa2/
                     Feb 17 15:04  arxivqa3/
                     Feb 17 14:47  captcha/
                     Feb 17 14:53  captcha2/
                     Feb 24 17:22  julien/

# Recursive listing
hf buckets list julien-c/my-training-bucket/art -h -R
    423.6 MB         Feb 17 14:29  art/train-00000-of-00011.parquet
    441.0 MB         Feb 17 14:29  art/train-00001-of-00011.parquet
    521.7 MB         Feb 17 14:29  art/train-00002-of-00011.parquet
    481.4 MB         Feb 17 14:29  art/train-00003-of-00011.parquet
    444.6 MB         Feb 17 14:29  art/train-00004-of-00011.parquet
    461.6 MB         Feb 17 14:29  art/train-00005-of-00011.parquet
    466.4 MB         Feb 17 14:29  art/train-00006-of-00011.parquet
    486.3 MB         Feb 17 14:29  art/train-00007-of-00011.parquet
    477.0 MB         Feb 17 14:29  art/train-00008-of-00011.parquet
    454.0 MB         Feb 17 14:29  art/train-00009-of-00011.parquet
    483.1 MB         Feb 17 14:29  art/train-00010-of-00011.parquet

# Tree view
hf buckets list julien-c/my-training-bucket --tree -h -R
                        ├── art/
423.6 MB  Feb 17 14:29  │   ├── train-00000-of-00011.parquet
441.0 MB  Feb 17 14:29  │   ├── train-00001-of-00011.parquet
521.7 MB  Feb 17 14:29  │   ├── train-00002-of-00011.parquet
481.4 MB  Feb 17 14:29  │   ├── train-00003-of-00011.parquet
444.6 MB  Feb 17 14:29  │   ├── train-00004-of-00011.parquet
461.6 MB  Feb 17 14:29  │   ├── train-00005-of-00011.parquet
466.4 MB  Feb 17 14:29  │   ├── train-00006-of-00011.parquet
486.3 MB  Feb 17 14:29  │   ├── train-00007-of-00011.parquet
477.0 MB  Feb 17 14:29  │   ├── train-00008-of-00011.parquet
454.0 MB  Feb 17 14:29  │   ├── train-00009-of-00011.parquet
483.1 MB  Feb 17 14:29  │   └── train-00010-of-00011.parquet
                        ├── arxivqa/
495.9 MB  Feb 17 14:32  │   ├── train-00000-of-00164.parquet
518.3 MB  Feb 17 14:32  │   ├── train-00001-of-00164.parquet
495.5 MB  Feb 17 14:32  │   ├── train-00002-of-00164.parquet
486.6 MB  Feb 17 14:32  │   ├── train-00003-of-00164.parquet
490.4 MB  Feb 17 14:32  │   ├── train-00004-of-00164.parquet
...
```

## Managing Files

You can upload and download files directly from the bucket page on the Hub, or use the CLI and Python API for programmatic access. Bucket files are referenced using `hf://buckets/` paths (e.g., `hf://buckets/username/my-bucket/path/to/file`). The `hf buckets cp` command handles individual file transfers while `hf buckets sync` is better suited for directories. All commands work in both directions — local-to-remote and remote-to-local.

If your data already lives in a model, dataset, or Space repository (or another bucket), you can copy it **server-side** with `hf buckets cp` — no download or re-upload required. See [Copying files between repos and buckets](#copying-files-between-repos-and-buckets).

### Uploading files

For quick uploads, you can drag and drop files directly on the bucket page in your browser. For programmatic use, `hf buckets cp` copies individual files into a bucket. The source is a local path and the destination is an `hf://buckets/` path. You can also pipe data from stdin, which is handy for programmatically generated content.

**CLI:**
```bash
# Upload a single file
hf buckets cp ./model.safetensors hf://buckets/username/my-bucket/models/model.safetensors

# Upload from stdin
cat config.json | hf buckets cp - hf://buckets/username/my-bucket/config.json
```

In Python, use `batch_bucket_files` to upload one or more files in a single call. Each entry is a tuple of `(local_path, remote_path)`.

**Python:**
```python
from huggingface_hub import batch_bucket_files

batch_bucket_files(
    "username/my-bucket",
    add=[
        ("./model.safetensors", "models/model.safetensors"),
        ("./config.json", "models/config.json"),
    ],
)
```

For more upload options (raw bytes, combined upload+delete, etc.), see the [`huggingface_hub` upload guide](https://huggingface.co/docs/huggingface_hub/guides/buckets#upload-files).

### Downloading files

You can download individual files directly from the bucket page on the Hub by clicking on them. For programmatic access, downloading mirrors the upload syntax — swap the source and destination in `hf buckets cp`. You can also stream a file to stdout by using `-` as the destination, which lets you pipe bucket contents directly into other tools.

**CLI:**
```bash
# Download a single file
hf buckets cp hf://buckets/username/my-bucket/models/model.safetensors ./model.safetensors

# Download to stdout and pipe
hf buckets cp hf://buckets/username/my-bucket/config.json - | jq .
```

In Python, use `download_bucket_files` with a list of `(remote_path, local_path)` tuples.

**Python:**
```python
from huggingface_hub import download_bucket_files

download_bucket_files(
    "username/my-bucket",
    files=[
        ("models/model.safetensors", "./local/model.safetensors"),
        ("config.json", "./local/config.json"),
    ],
)
```

For faster downloads using pre-fetched metadata, see the [`huggingface_hub` download guide](https://huggingface.co/docs/huggingface_hub/guides/buckets#download-files).

### Syncing directories

The `sync` command works like `rsync` or `aws s3 sync` — it compares source and destination and only transfers files that have changed. This is the most efficient way to keep a local directory and a bucket in sync. By default, `sync` only adds and updates files. Pass `--delete` to also remove files at the destination that no longer exist at the source. Use `--dry-run` to preview what would happen without actually transferring anything.

**CLI:**
```bash
# Upload a local directory to a bucket
hf buckets sync ./data hf://buckets/username/my-bucket/data

# Download from a bucket to a local directory
hf buckets sync hf://buckets/username/my-bucket/data ./data

# Sync with deletion of extraneous files
hf buckets sync ./data hf://buckets/username/my-bucket/data --delete

# Preview what would be synced without executing
hf buckets sync ./data hf://buckets/username/my-bucket/data --dry-run

# Plan and apply: review the sync plan before executing
hf buckets sync ./data hf://buckets/username/my-bucket/data --plan sync-plan.jsonl
# ... review the plan file, then apply it
hf buckets sync --apply sync-plan.jsonl
```

> [!TIP]
> `hf sync` is a convenient alias for `hf buckets sync`.

**Python:**
```python
from huggingface_hub import sync_bucket

# Upload a local directory to a bucket
sync_bucket("./data", "hf://buckets/username/my-bucket/data")

# Download from a bucket to a local directory
sync_bucket("hf://buckets/username/my-bucket/data", "./data")
```

The `sync` command supports filtering (`--include`, `--exclude`), comparison modes (`--ignore-times`, `--existing`), and a **plan-and-apply** workflow to review operations before executing them. For the full set of options, see the [`huggingface_hub` sync guide](https://huggingface.co/docs/huggingface_hub/guides/buckets#sync-directories).

### Deleting files

Since buckets are non-versioned, deletions are immediate and permanent — there is no way to recover a deleted file. Use `--dry-run` to double-check before removing files, especially when using `--recursive`.

**CLI:**
```bash
# Remove a single file
hf buckets rm username/my-bucket/old-model.bin

# Remove all files under a prefix
hf buckets rm username/my-bucket/logs/ --recursive

# Preview what would be deleted
hf buckets rm username/my-bucket/checkpoints/ --recursive --dry-run
```

**Python:**
```python
from huggingface_hub import batch_bucket_files

batch_bucket_files("username/my-bucket", delete=["old-model.bin", "logs/debug.log"])
```

For more deletion options (pattern-based filtering, recursive removal, etc.), see the [`huggingface_hub` delete guide](https://huggingface.co/docs/huggingface_hub/guides/buckets#delete-files).

### Copying files between repos and buckets

You can copy [Xet](./xet/index)-tracked files from any repository (model, dataset, Space) or bucket into a destination bucket without re-uploading the data. The copy is server-side: only the Xet content hashes are migrated, so even very large files are copied instantly thanks to [chunk-level deduplication](./xet/deduplication).

> [!NOTE]
> Only Xet-tracked files are copied server-to-server. Small non-Xet files (e.g., config files and READMEs) are automatically downloaded and re-uploaded. Server-side copy also requires the source and destination to be in the same storage region.

**CLI:**
```bash
hf buckets cp \
  hf://datasets/HuggingFaceFW/fineweb/data \
  hf://buckets/username/fineweb-data
```

**Python:**
```python
from huggingface_hub import HfApi

api = HfApi()

api.copy_files(
    "hf://datasets/HuggingFaceFW/fineweb/data",
    "hf://buckets/username/fineweb-data",
)
```

You need read access to the source repository or bucket and write access to the destination bucket.

You can also copy files from a bucket to a repository (model, dataset, Space), with `huggingface_hub>=2.9.0`. The destination must be a Xet V2 repository, otherwise the copy raises a `ValueError`. Large files are copied server-side, while files under 100 kB become regular git files. The bucket and the repository must be in the same storage region.

```bash
hf cp hf://buckets/username/my-bucket/checkpoints/ hf://username/my-model/
```

### File metadata

Besides its content, a bucket file can store a modification time (`mtime`, in milliseconds, plus optional `mtimeNanos` from 0 to 999999), a `contentType`, and a POSIX `mode` (`st_mode`, as a decimal integer). The mode lets filesystem tools such as [hf-mount](./storage-buckets-access#mount-as-a-local-filesystem) persist `chmod` and symlinks:

- Permission bits, e.g. `0o755` = `493`.
- Optionally the file-type bits of a regular file (`S_IFREG`, `0o100000`) or a symlink (`S_IFLNK`, `0o120000`). A symlink is a file whose content is the link target. Other file types (e.g. directories) are rejected with a `400`; directories have no stored mode.

Uploads from local paths with `huggingface_hub` keep the file's POSIX mode (exposed as `BucketFile.mode`). On Unix downloads, `huggingface_hub` restores only the executable bit (like git) and leaves other permission bits to your local umask; Windows and files uploaded without a mode are left unchanged. See the [`huggingface_hub` download guide](https://huggingface.co/docs/huggingface_hub/guides/buckets#download-files) for details.

Files are written with `POST /api/buckets/<owner>/<bucket-name>/batch`, an NDJSON body with one operation per line. `addFile`, `copyFile` and `updateMetadata` lines must come before `deleteFile` lines:

```json
{"type": "addFile", "path": "bin/run.sh", "xetHash": "...", "mtime": 1758014505000, "mode": 33261}
{"type": "updateMetadata", "path": "data/train.txt", "mode": 420}
{"type": "deleteFile", "path": "data/old.txt"}
```

`addFile` and `copyFile` set the file's whole state: `mtime` and `mode` are cleared when omitted, so a client that doesn't know about modes and overwrites a symlink turns it into a regular file. `updateMetadata` changes only the fields you pass (`mtime`, `mtimeNanos`, `contentType`, `mode`) on an existing file, without touching its content or `uploadedAt`; a missing file is reported in the response's `failed` list.

When reading, `mode` is returned on tree and paths-info entries, `/buckets/<owner>/<bucket-name>/resolve/<path>` sends it in an `X-File-Mode` header (decimal), and the Xet file info (`Accept: application/vnd.xet-fileinfo+json`) includes `mtime`, `mtimeNanos` and `mode`.

## Tracking Changes

Buckets are mutable, so tools that keep a view of a bucket — mounts, filesystem layers, sync daemons, dashboards — need to know when files change. Two mechanisms are available:

- [Webhooks](./webhooks#buckets): HTTP callbacks to a server you control, or a [Job](./jobs) started on each change — see [Process new files in a bucket with Jobs](./webhooks-guide-bucket-jobs).
- **Live follow**: a server-sent events stream your client subscribes to.

### Live follow

`GET https://huggingface.co/api/buckets/<owner>/<bucket-name>/events` streams a bucket's file changes as [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events). The request must carry `Accept: text/event-stream` (otherwise it returns a `400`), and it requires the same read access as listing the bucket — no token is needed for a public bucket. See the [OpenAPI spec](https://huggingface.co/spaces/huggingface/openapi#tag/buckets/GET/api/buckets/{namespace}/{repo}/events) for the full parameter and response schema.

```bash
curl -N -H "Accept: text/event-stream" \
  -H "Authorization: Bearer $HF_TOKEN" \
  "https://huggingface.co/api/buckets/username/my-bucket/events"
```

> [!TIP]
> In Python, you don't need to consume the stream yourself. [`HfFileSystem`](/docs/huggingface_hub/guides/hf_file_system#keep-listings-fresh) follows it for you with `live_follow=True`, so its cached listings stay current when another process changes the bucket:
>
> ```python
> from huggingface_hub import HfFileSystem
>
> hffs = HfFileSystem(live_follow=True)
> hffs.ls("buckets/username/my-bucket/data")  # starts following the bucket
> ```
>
> Libraries that take fsspec `storage_options` (pandas, PyArrow, ...) accept it too.

The stream emits four event types:

| Event       | Data                                                  | Meaning                                                                                       |
| ----------- | ----------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `ready`     | `{"cursor": "..."}`                                   | Any requested replay is done and live changes follow.                                         |
| `changes`   | `{"cursor": "...", "changes": [...]}`                 | A batch of file changes, coalesced over a short window.                                       |
| `reset`     | `{"reason": "cursor_too_old"}`                        | The resume point cannot be replayed; the stream ends and you should re-list the bucket.       |
| `reconnect` | `{"cursor": "..."}`                                   | The server is closing the stream on purpose; reconnect with that cursor.                      |

Each entry in `changes` has a `path` and an `op` (`add`, `update`, or `delete`). An `add` or `update` also carries the fields that changed — `size`, `xetHash`, `uploadedAt`, `mtime`, `mtimeNanos`, `mode` — so an `update` may be as small as a new `uploadedAt` when a file was re-uploaded identically, or only the fields an [`updateMetadata`](#file-metadata) changed. `contentType` is only sent on an `update` that changed it. Fields that did not change are omitted; `mtime`/`mtimeNanos`/`mode` may also be `null` when an upload cleared them, so treat absent and `null` alike.

```
event: ready
data: {"cursor":"..."}

event: changes
data: {"cursor":"...","changes":[{"path":"data/train.txt","op":"add","size":20,"uploadedAt":"2026-09-16T09:21:45.000Z"},{"path":"data/old.txt","op":"delete"}]}
```

**Resuming.** A new stream starts from the moment you connect. To also get the changes you missed, pass the last `cursor` you received (every `ready` and `changes` event carries one) as `?cursor=<cursor>`, or a timestamp as `?since=<ISO timestamp>` (inclusive, e.g. `2026-09-16T09:21:45Z`).

Only the **last ~15 minutes** of changes can be replayed. If your `cursor` or `since` is older than that, you receive `reset` instead of a replay: list the bucket once to rebuild your view, then follow again from the `cursor` of the new stream's `ready` event. Resuming is meant to bridge short gaps such as a dropped connection or a restart; a client that has been away longer should expect to re-list.

**Reconnecting.** Long-lived connections are recycled: about every 20 minutes (and during deployments) the server sends `reconnect` and then ends the stream. Treat *any* end of the stream the same way — reconnect with the last cursor you received. A `: ping` comment is sent every 30 seconds to keep the connection alive, so a stream that goes fully silent can be considered dead.

A `503` response means live follow is momentarily unavailable — retry after the delay in the `Retry-After` header.

## Pre-warming and CDN

Buckets live on the Hub's global storage by default. For workloads where storage location directly affects throughput you can **pre-warm** bucket data to bring it closer to your compute.

Pre-warming caches files at edge locations near specific cloud providers and regions, so your jobs read data locally instead of pulling it across regions. This is especially useful for:

- Training clusters that need fast access to large datasets or checkpoints
- Multi-region setups where different parts of a pipeline run in different clouds
- Distributing large artifacts to many consumers worldwide

See [hf.co/storage](https://huggingface.co/storage) for available regions and details on enabling pre-warming.

## Use Cases

### Training checkpoints and logs

When running training jobs (e.g., via [Jobs](./jobs)), save checkpoints and logs to a bucket. Unlike a Git repo, you can overwrite the latest checkpoint without accumulating version history, and `sync` ensures only changed data is transferred.

```bash
# After each evaluation step, sync checkpoints to a bucket
hf sync ./checkpoints hf://buckets/my-org/training-run-42/checkpoints
```

Because buckets are built on [Xet](./xet/index), successive checkpoints where large parts of the model are frozen benefit from chunk-level deduplication. Only the changed chunks are uploaded.

On Jobs, you can also mount the bucket and write checkpoints to it directly. See [Train models on Jobs](./jobs-training#after-it-ends).

### Data processing pipelines

Buckets serve as staging areas for data processing workflows. Process raw data, write intermediate outputs to a bucket, then promote the final artifact to a versioned [Dataset](./datasets) repository when the pipeline completes. This keeps your versioned repo clean while giving your pipeline fast mutable storage. [datatrove](./storage-buckets-integrations#datatrove) supports this pattern directly.

If the destination is a Xet V2 repository, you can [copy the final files from the bucket](#copying-files-between-repos-and-buckets) without re-uploading the large ones.

### Agentic storage

AI agents need scratch storage for intermediate results, tool outputs, traces, and working memory. Buckets provide a Hub-native place for this data: fast mutable access without Git overhead, standard Hugging Face permissions, and addressable via `hf://buckets/` paths across the Hub ecosystem.

### Rolling backups

Buckets are well-suited for maintaining rolling backups. With a Git-based [Dataset](./datasets) repository, deleting outdated files doesn't free storage — Git history retains every past version, so you'd need to squash commits or rewrite history to actually reclaim space. With buckets, old files are truly gone once deleted, and you only pay for what's currently stored.

```bash
# Sync today's backup, removing files that no longer exist locally
hf sync ./daily-backup hf://buckets/my-user/backups/latest --delete
```

### Linking models to buckets

You can create a two-way link between a model and a bucket by adding the `buckets` field to the model card metadata. The linked models will then appear on the bucket page, and the bucket will appear as a tag on the model page.

```yaml
# In the model card YAML frontmatter
buckets:
- my-org/my-bucket
```

See [Specifying a bucket](./model-cards#specifying-a-bucket) in the model cards documentation for more details.

## Pricing

Storage Buckets are billed based on the amount of data stored, with simple per-TB pricing. Enterprise plans benefit from dedup-based billing, where shared chunks across files directly reduce the billed footprint.

As for other repositories, buckets are free to create and have a free storage allowance. For usage above the [free tier](https://huggingface.co/docs/hub/storage-limits), see [hf.co/storage](https://huggingface.co/storage). For general billing information, see the [Billing](./billing) documentation.
