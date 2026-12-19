# pipelab-public

Public twin of a private CI/CD security training lab: a small FastAPI application used to
exercise GitHub security features that are only free on public repositories.

> **Warning: deliberately insecure training target.** This repository will contain
> intentional weaknesses and **fake** secrets (some of them are canary tokens: using them
> only alerts the owner). Nothing here protects anything real.
>
> **Contributions are not accepted.** Issues are disabled, interactions are limited to
> collaborators, and workflows from external pull requests never run without approval.
> This repository only uses GitHub-hosted runners.

## Background

The lab follows a software change from the developer's laptop to production, one link of
the chain at a time: build the naive version, exploit it, detect it, harden it. Most of
the lab runs in a private repository. This public twin exists for the exercises that need
features GitHub only offers for free on public repositories (secret scanning and push
protection, rulesets, code scanning, dependency review, environments, artifact
attestations).

## Install

Prerequisites: [git](https://git-scm.com/), [uv](https://docs.astral.sh/uv/),
[Docker](https://docs.docker.com/get-docker/).

```sh
git clone https://github.com/totama-pipelab/pipelab-public.git && cd pipelab-public
sh scripts/install-git-hooks.sh   # optional: backup of every commit to a "drive" remote
```

## Usage

```sh
docker build -t pipelab:dev .
docker run --rm -p 8000:8000 pipelab:dev
curl localhost:8000/health   # {"status":"ok"}
```

## Tests

To run tests :

```sh
sh scripts/check.sh   # lint, format check, strict type check, tests
```

## License

Training material, no license granted.
