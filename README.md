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


## Health check

`GET /healthz` returns `200` with the body `ok` (`text/plain`). All other paths
return the usual greeting.
