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

> SHA256:dVjzGIdV7d6cwKIeZiCoRMa2gMvSKfGZAvHf4gMiMao (ED25519)
> SHA256:aBG5R7IomF4BSsx/h6tNAUVLhEkkaNGB8Sluyh/Q/qY (ECDSA)
> SHA256:uqjYymysBGCXXiMVebB8L8RIuWbPSKGBxQQNhcT5a3Q (RSA)
> SHA256:IL0b936CC6dYQ6cNwcdrLtIz0p0keo2oo/1MsZDKswk (MLDSA44-ED25519)

You can add the following SSH key entries to your `~/.ssh/known_hosts` file to avoid manually verifying Hugging Face hosts:

```
hf.co ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAINJjhgtT9FOQrsVSarIoPVI1jFMh3VSHdKfdqp/O776s
hf.co ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBL0wtM52yIjm8gRecBy2wRyEMqr8ulG0uewT/IQOGz5K0ZPTIy6GIGHsTi8UXBiEzEIznV3asIz2sS7SiQ311tU=
hf.co ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDtPB+snz63eZvTrbMY2Qt39a6HYile89JOum55z3lhIqAqUHxLtXFd+q+ED8izQvyORFPSmFIaPw05rtXo37bm+ixL6wDmvWrHN74oUUWmtrv2MNCLHE5VDb3+Q6MJjjDVIoK5QZIuTStlq0cUbGGxQk7vFZZ2VXdTPqgPjw4hMV7MGp3RFY/+Wy8rIMRv+kRCIwSAOeuaLPT7FzL0zUMDwj/VRjlzC08+srTQHqfoh0RguZiXZQneZKmM75AFhoMbP5x4AW2bVoZam864DSGiEwL8R2jMiyXxL3OuicZteZqll0qfRlNopKnzoxS29eBbXTr++ILqYz1QFqaruUgqSi3MIC9sDYEqh2Q8UxP5+Hh97AnlgWDZC0IhojVmEPNAc7Y2d+ctQl4Bt91Ik4hVf9bU+tqMXgaTrTMXeTURSXRxJEm2zfKQVkqn3vS/zGVnkDS+2b2qlVtrgbGdU/we8Fux5uOAn/dq5GygW/DUlHFw412GtKYDFdWjt3nJCY8=
hf.co ssh-mldsa44-ed25519 AAAAE3NzaC1tbGRzYTQ0LWVkMjU1MTkAAAVAx0ad3Pk/wOBP6GFRvGYu0PAsuJo+K1q3q2r5KUMhAuzKRsCk6vz98izndEWoE9qg2D+QwOPxi5FLHxTUvFvmsW20CXWtBBOKqrCAJ0G0+6LrcnQ+RUauuOz9w5s1wAWEnXxOuepfRtHC0Fe3sy9SCfIQgAc1VrwNVMjZrkSQMxeknXmtMtQkSYda/FzCNyQOPbL9VfrGowGUFVeg0PzVqMxIm8RCE9flNXKX53XmrItEaJO3Z35Nq+DOr8O9wkLuqNNcb++dpsEFNYMstKfKSG6aU3tKBvr9iKKGsL7PEtuZZbHaIQf78A6ptUTz+BgYYsuKgPwBRd/+Ei5rzY+Zst3J/xyV8kWjxBSD/0saduvVEgmrpfMMjWYEx+7retwIeV1KVX44HtlosOohkoc9ppELmkg9CKfjvpwLuu3oUCk5VdGIvAhdR07/FhFdirSuKEk4I4suv1JQ/V44kWaDKomnTPMNXl0sgEBPi1GMddhIWzU+fMfUtIO46phHW8o2IuBzF3Q8DHP2lvpdSRyH0KWNMiEKEqRsUVxr9O0KJbq0Q7AIPTVHuAuK0NA4AIpfsl7FF1K1WcgcTmTfyRXQVzZpmu3z/ZQYAWReDDxkOw19oUqat9zOtAOUbeFTRGt2iVgeZf1YevUY1mNu+sXI8XAQZ19C039Ng2sHddIqPp50RSZ/0oYIDJEetKnnJc0uWcmpgWIncuR1MH1T39ZEpsi2cevHWeQgXjlgZLBpMf13gAgNYdFPPUmYUZ3FAmJkByN6/ldg2E9Hf18WsVHQZi2j/5ALFcBQZEe2ULCcpQESapamRatt8wAIGQ7gVlOblW+7pQTunx48+KJxDxxw09fFtyQkx3Uci3ioJC89JFWREA/xDSTEMf2n6nHqRO6sPZRT46hjdfwSErtqyZzEjhs0ZYBNSFx1RhoNBod8s6Bre7camuhfZ8RCdr+lUKix/cKg7C1So5/S+tvZ9+W6HZmGhxaArAaxTB20RIFD+EPR6ZnLAMOlY2CKK/ZKt7vkFiLvDaiAfOA9Pay4K63gAiAew0ZxEPw8CVS+qqzNdkPPmKDrzZlB61YIH96+iYy/rf4QaTzMa/acWlBsYD0ED4K/H9YI15yUR6XAPEik8SLftab24kCmIit5ocD9em8ooTJTOunfhgQYxDqeGE8Zv97HzpHrE2jKAujx1V+7y9Kd8lxLOw/2gkAPSXNvFv91k64rjXoFd13ToCKFTrR03uTcDr7HWdpDcUqhACT+X6mUOkmcm0wQdhmQWGhbNTdrpYpw09gxr3z4aVXDuOIgBmsX0GBH1zZVe9XSajLQT+BA/rOZaQav10LqzGg+JgZPZSKyBcbVP+a6AV2YwlNr8OIBxEnP+60gLWDd33CQqtZ325ed/ubMyZe8yIamZWwFYMhHmeKiMw52axqyfvyd63AxjGxbyh/Quc0HATb1RKiBb2Ogb1jnFpLcQrQDHstOu2vyeamerX4aueMPqvTYMTIoEpXKjRZOSgMjobJ8GJWpwU21+aGhPeXZeo20pWOFjU2BuwaiusRrID1JmrTPairr9yg4zag7oZIucTyCTvU5FieYZOpgpwsypzjCJiTTNeoGAcxJPxuOjBbGnDOeYLU+mt6YNk5QxuluIOTDXHpBBAhWaLoAZMJBNKEPmQLDF9T+Qx7/HiFAAHPzXrHLg02XfM8vyWF2/AOPMy+Ok0m9oThpoQbN9Mx83yaaejwmybT1USc+RdWTNyuqnVvtcbDqQmXXoyY8Zyj8Y+z9KYwrH/AAxJnkpJA9vqPyY7Vx
```
