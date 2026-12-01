FROM docker.io/library/python:3.15-alpine

WORKDIR /app
COPY --chown=10001:10001 server.py /app/server.py

USER 10001:10001
EXPOSE 8000

CMD ["python3", "-u", "/app/server.py"]
# ruleset test
