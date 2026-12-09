# Git over SSH

You can access and write data in repositories on huggingface.co using SSH (Secure Shell Protocol). When you connect via SSH, you authenticate using a private key file on your local machine.

Some actions, such as pushing changes, or cloning private repositories, will require you to upload your SSH public key to your account on huggingface.co.

You can use a pre-existing SSH key, or generate a new one specifically for huggingface.co.

## Checking for existing SSH keys

If you have an existing SSH key, you can use that key to authenticate Git operations over SSH.

SSH keys are usually located under `~/.ssh` on Mac & Linux, and under `C:\\Users\\<username>\\.ssh` on Windows. List files under that directory and look for files of the form:

- id_rsa.pub
- id_ecdsa.pub
- id_ed25519.pub
- id_mldsa44_ed25519.pub

Those files contain your SSH public key.

> [!NOTE]
> DSA (`ssh-dss`) keys are not supported. If your only key is a DSA key (`id_dsa.pub`), [generate a new key](#generating-a-new-ssh-keypair).

If you don't have such file under `~/.ssh`, you will have to [generate a new key](#generating-a-new-ssh-keypair). Otherwise, you can [add your existing SSH public key(s) to your huggingface.co account](#add-a-ssh-key-to-your-account).

## Generating a new SSH keypair

If you don't have any SSH keys on your machine, you can use `ssh-keygen` to generate a new SSH key pair (public + private keys):

```
$ ssh-keygen -t ed25519 -C "your.email@example.co"
```

The Hub also accepts post-quantum `ssh-mldsa44-ed25519` keys (a composite of ML-DSA-44 and Ed25519), for Git over SSH as well as for SSH access to Spaces and Jobs. With OpenSSH 10.6 or later, you can generate one with:

```
$ ssh-keygen -t mldsa44-ed25519 -C "your.email@example.co"
```

We recommend entering a passphrase when you are prompted to. A passphrase is an extra layer of security: it is a password that will be prompted whenever you use your SSH key.

Once your new key is generated, add it to your SSH agent with `ssh-add`:

```
$ ssh-add ~/.ssh/id_ed25519
```

If you chose a different location than the default to store your SSH key, you would have to replace `~/.ssh/id_ed25519` with the file location you used.

## Add a SSH key to your account

To access private repositories with SSH, or to push changes via SSH, you will need to add your SSH public key to your huggingface.co account. You can manage your SSH keys [in your user settings](https://huggingface.co/settings/keys).

To add a SSH key to your account, click on the "Add SSH key" button.

Then, enter a name for this key (for example, "Personal computer"), and copy and paste the content of your **public** SSH key in the area below. The public key is located in the `~/.ssh/id_XXXX.pub` file you found or generated in the previous steps.

Click on "Add key", and voilà! You have added a SSH key to your huggingface.co account.

> [!NOTE]
> If you're a member of an organization that enforces [SSO](./security-sso-basic#access-tokens-and-ssh-keys), authorize your SSH key for it before pulling or pushing its repositories: open the menu next to the key, click **Configure SSO**, then **Authorize** next to the organization.


## Testing your SSH authentication

Once you have added your SSH key to your huggingface.co account, you can test that the connection works as expected.

In a terminal, run:
```
$ ssh -T git@hf.co
```

If you see a message with your username, congrats! Everything went well, you are ready to use git over SSH.

Otherwise, if the message states something like the following, make sure your SSH key is actually used by your SSH agent.
```
Hi anonymous, welcome to Hugging Face.
```

## Hugging Face's SSH key fingerprints

Public key fingerprints can be used to validate a connection to a remote server.

These are the public key fingerprints of `hf.co`:

```
SHA256:dbt2eFXulrxTk9MqjCF0R7u389eHU31jtukZ0H0S9XA (ED25519)
SHA256:OLPPfgCLE0YHfCAibysvBRBrrHuY41Rn5ioaaYxpu2Q (ECDSA)
SHA256:Lr8HviRpbPoK+9BBl617fr3g8ZwBAEqgyFvVM3IxzkM (RSA)
SHA256:aFj2Bc9LTzUCvve365QR4mhIuEwJ+hN0SFirsgvPPAw (MLDSA44-ED25519)
```

You can add the following SSH key entries to your `~/.ssh/known_hosts` file to avoid manually verifying Hugging Face hosts:

```
hf.co ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGNYgm/8BnQtYUvEuKYVv0k7zbhdJO7P+EdZMOlMqVVb
hf.co ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBIOTmDkOLWHOIH2nB1qUxbTJPl2doeJggbpF5XKz3G+5XYXC+5iMKAnJDPTaqNZnVq7ErjssZPhl16Xbv4B/QMw=
hf.co ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDPuuzMyquz4wVXYbgJeWfiwM/wxksF0fjvcm1iFPBZLMuHXkOFScEz7OYdXxWYu8k3Pe33xJdxLlm6u4ZrqGB5VoW3M8o97fsnTpEiRKpRIafvA7vDRgi4xy/67pUcFJKopm3MgNOLKbIzEW8F+swls/AhK4PYlVhvSRa7F/ZaqioVfgcWdV4+roMP86ldG6TNx8t2Z3KbeQfCIc8Nn1x7o3nLsa0wppNTTcdRQ9dBBufOWyQ1VqoZTu1iRD5FZBy/G0+HmTqBJbAKsTwJagCloBdP4glf8lnRdQBWTK30HD1O2V52WCtSqlBiA6xtlc7somP7ytnYapyh6z7wvM5QBC/7PMnnv5Bm4ENKXjPNOKitSjhj1v4I121Kd2jt2KFgHx/Tm80TJKZrut6VUlFhEJlFdj1cv89Tqr8zAgEnpPI9Q7I8S+q+uvG6sD6yxZ1RJW0wrngE0/xVYys7VtYhqwLUwdsO458OvIkNTjmyF7zQ4RXSWw6vN/aXGiGVNX8=
hf.co ssh-mldsa44-ed25519 AAAAE3NzaC1tbGRzYTQ0LWVkMjU1MTkAAAVA2xOEEJMkk3/0wcFK3gTd3iooLR0i7zDam1mFGOnf+s9/SN92OJHEpaEdYG5htXhZrI6A9eogJKDjd/7VmASuSPhZaDSdr+doXHn3/26STRgzn71AFtRfWNhZdlhfFuH+8ZXgpjG4WJro2NHmDZGIXG03IFT+NPVLUJcEiCsgp+wBOf2IifSMZ9LhtSAdYHhIfb3vGfUcjh8fvJrB1I3rojW/N+yYKitwd3rvn5EpkzXK2ANPb4QO99kBRnwR6+W9WGEYWxyhyorGq3BIs4OO1q1fR0hhOaSPlDaluI+wADhBZiHx15R2Pc52Tkvwa5ViXn4Q2hZJmdr6l42JRNE3YC3Ww7rGzyjfBzMddBNNha0KvOIb9lnN3KLDwJWDMAklP8BA8yU9o97VuLJusCm6KknGx9LgHvD0C6yUCMb+IfJLbvvVnLn1ZE96M01gfk85x1FRlc/C97wWK/yx/cKxBaehvKVz93o02nlG5/IXd3FY8xcOtX6eJm/OQEA0VidJZ29eVOdEWuLqcS8oo083PdRCh9QfPwat68qLaA+lVxKu2ycr5GzLXaHgvN+/WUVhwhbXQlSHHl2oAEJcX/FCsGmeyr0Cj8XoNK1wu64mFFPPsbUQXJ3Ave1EJUu/PXXHdosOF/XVVgeIzgxnERYP6CNt/BAfc94+aDPRb6CnpWghUfndmR3gxPiYgeVfVGTlYctyhd1dRRaEMMEEx6O+LxjERat8k2VbU+Msm6W5jvwBVUbXkqiygXMMiEb0myzKxi+8so+Dfg7RYIJPksT6BCtA7ySUPU27ujs2UYNnJxNHaHFwBfgn2C+mmZNGRjVm58hxbZdx/zYiwCq+a6fxx2Emx+nTyC8BPZlcn2GAj9mYfrECdXykqSxVp1hgp4vP49shLCi5kuFmI69TmamTIZaBfl54+7qAzy+udl3y+f7X+rYv8IWjX/HE3V4rnsvDH/gf5oYW6Tu/g8Qspv6OIGvAyh2NM6LZaY7bEyBC6TUu0PqUCC9mrB6qry6ukIMKW4S4Tf5FJQiAmnhb82h22q4mgW7pKL2q2jscWFcQQeE4ZMnde1LOLmqrjvSmvfJovmXL9DLe1717ORZIE1E6Wf5Jf6XdUPscDGIKi/CCW5CoAU2AMRmxsqrF4YJK4Rr9N2UYBqloD03alH0JosfkfvQY4teHxEoboCftW56bf0wkjRdEEePHa0qxKRukzkoLX/z6qTPXkMf+fuNspbMezrY4hFJpw/j0YBmBIkTqnWeAfhA/vVxNbgzBTHTcVOodNCEzMfRjqyS0oDeUImVpHhxIrHNV46mWIJEKN98ptL+t2ayXysvyFXJTAUckaPdNbdwuCwpozeWSIJvXYrpxRQY492gqfye6bhClH8DxJHAOHSekYSzWoYMPbKIwUUV1pqQMxNnDK/YrlToA4rfJyaWDmYh7S6eNj/WOFHXnE1r4brITkEvbmu4lMvnH0mu2KFMFn0w+FsHfeSJLe8OBp+er/cYBK2ypO/Qx4oi6tyYmP1e+htFmnKCg/k4hZZDl7CYyUacIkgNkIvj99PzMvQo0ZssicQu+qE/yCuGeP2y/6FkbUkCBh6uQs3Q2JMosZyFbpqMrrkjnxRRQRS1k3oJ2L7RcKfHscpMhp9ySeGuavGE5PpCjbboeWwKFmxsQzRhXBM1RM5LDvHUhqFLFR+9eb1zgmZAifWRnHisq72SQRMGacMmurq+kDxb519EdYpLNSg/3eMw9xwzkMxb40QTCSoehhuJ3QoJSTsnuv3efLQC6CNDxNUGXMQnaKCBH
```

> [!WARNING]
> Add the `ssh-mldsa44-ed25519` line only if your SSH client supports it: `ssh -Q key | grep -x ssh-mldsa44-ed25519` prints the type with OpenSSH 10.6 or later. Older clients can still connect with this line in the file, but `ssh-keygen -R` and `ssh-keygen -H` then refuse the whole file and leave it unchanged, for every host. If this already happened, remove the `ssh-mldsa44-ed25519` line from your `known_hosts` file.
