FROM ubuntu:latest

RUN apt-get update && apt-get install -y \
    python3 \
    python3-tk \
    python3-pip \
    x11-apps \
    xauth \
    && rm -rf /var/lib/apt/lists/*

ENV DISPLAY=host.docker.internal:0

WORKDIR /app

COPY myapp.py /app/

CMD ["python3", "myapp.py"]
