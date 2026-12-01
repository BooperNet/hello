# BooperNet hello service

This repo contains a small Python service for testing the BooperNet Cloudflare
Tunnel. It listens on port 8000 inside the container and is reachable by the
Tunnel connector as `http://hello:8000` over the shared `boopernet-tunnel`
Podman network.

Start the service in the foreground with Podman Compose:

```sh
podman compose up --build
```

The shared network must exist first; see the Podman runtime instructions in
the sibling `infra` repo. No host port is published. Stop the service with
Ctrl+C.

## Tests and CI

Run `python3 -m unittest -v`.

Pull requests run the shared
[container workflow](https://github.com/BooperNet/ci). It builds the image, runs
the tests in it, and checks that the container starts and answers. Files in
[`.github/CODEOWNERS`](.github/CODEOWNERS) need the owner's review.

## Endpoints

- `/` returns the greeting `Hello from BooperNet!`.
- `/healthz` returns `ok`. It also supports `HEAD`.
- `/version` returns `1`.
