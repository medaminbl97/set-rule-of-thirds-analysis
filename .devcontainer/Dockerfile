# Base image
FROM python:3.12-alpine

# Set environment variables for Python
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Install system dependencies for Python and common libraries
RUN apk update && apk add --no-cache \
    bash \
    build-base \
    gcc \
    musl-dev \
    libffi-dev \
    openssl-dev \
    python3-dev \
    g++ \
    make \
    libpng-dev \
    freetype-dev \
    jpeg-dev \
    zlib-dev \
    git \
    vim \
    curl \
    openblas-dev \
    lapack-dev \
    libgfortran \
    && pip install --upgrade pip

# Set OpenBLAS environment variable for scikit-learn
ENV LD_LIBRARY_PATH=/usr/lib/openblas

# Set working directory
WORKDIR /workspace

# Install debugger tools (optional for dev)
RUN pip install debugpy
