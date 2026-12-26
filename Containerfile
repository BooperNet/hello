# Built by CI and by the deployer.
FROM docker.io/library/python:3.15-alpine@sha256:13776e2caf0d34b5e76aedb7cec8682d4912b694e2cfda15ec7391124c1d211b

WORKDIR /app
COPY --chown=10001:10001 server.py /app/server.py

USER 10001:10001
EXPOSE 8000

CMD ["python3", "-u", "/app/server.py"]
