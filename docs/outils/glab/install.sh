#!/bin/bash

# Installation de GitLab CLI (glab) à partir du paquet .deb des releases
# (voir https://gitlab.com/gitlab-org/cli/-/releases)

set -e

for TOOL in curl jq; do
    if ! command -v "$TOOL" &> /dev/null
    then
        echo "$TOOL is required (sudo apt-get update && sudo apt-get install -y $TOOL)"
        exit 1
    fi
done

ARCH=$(uname -m)
if [ "$ARCH" = "x86_64" ]; then
    TARGET_ARCH="amd64"
elif [ "$ARCH" = "aarch64" ]; then
    TARGET_ARCH="arm64"
else
    echo "Unsupported architecture: $ARCH (supported: x86_64, aarch64)"
    exit 1
fi

LAST_VERSION=$(curl -sS "https://gitlab.com/api/v4/projects/gitlab-org%2Fcli/releases?per_page=1" | jq -r '.[0].tag_name')
VERSION=1.141.0
FILENAME=glab_${VERSION}_linux_${TARGET_ARCH}.deb
URL=https://gitlab.com/gitlab-org/cli/-/releases/v${VERSION}/downloads

echo "-------------------------------------------------------------------"
echo "-- glab/install.sh - v$VERSION (latest=$LAST_VERSION)"
echo "-------------------------------------------------------------------"

TMP_DIR=$(mktemp -d)
trap 'rm -rf "$TMP_DIR"' EXIT

curl -sSfL -o "$TMP_DIR/$FILENAME" "$URL/$FILENAME"
curl -sSfL -o "$TMP_DIR/checksums.txt" "$URL/checksums.txt"
(cd "$TMP_DIR" && sha256sum --check --ignore-missing checksums.txt)

# lecture par l'utilisateur _apt
chmod 755 "$TMP_DIR"
sudo apt-get update
sudo apt-get install -y "$TMP_DIR/$FILENAME"

glab --version
