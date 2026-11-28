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

## Configuration

The listen port defaults to 8000 and can be changed with the `PORT`
environment variable (for example `PORT=9000 python server.py`). If you change
it, update the Tunnel connector target to match.
