#!/bin/bash

set -e

if ! command -v jq &> /dev/null
then
    echo "jq is required (sudo apt-get update && sudo apt-get install -y jq)"
    exit 1
fi

if ! command -v xz &> /dev/null
then
    echo "xz is required (sudo apt-get update && sudo apt-get install -y xz-utils)"
    exit 1
fi

ARCH=$(uname -m)
if [ "$ARCH" = "x86_64" ]; then
    TARGET_ARCH="amd64"
elif [ "$ARCH" = "aarch64" ]; then
    TARGET_ARCH="arm64"
else
    echo "Unsupported architecture: $ARCH (supported: x86_64, aarch64)"
    exit 1
fi

LAST_VERSION=$(curl --silent "https://gitea.com/api/v1/repos/gitea/tea/releases/latest" | jq -r .tag_name)
VERSION=0.16.0
FILENAME=tea-${VERSION}-linux-${TARGET_ARCH}.xz
URL=https://gitea.com/gitea/tea/releases/download/v${VERSION}/${FILENAME}
INSTALL_DIR=${INSTALL_DIR:-/usr/local/bin}

echo "-------------------------------------------------------------------"
echo "-- tea/install.sh - v$VERSION (latest=$LAST_VERSION)"
echo "-------------------------------------------------------------------"

TMP_DIR=$(mktemp -d)
trap 'rm -rf "$TMP_DIR"' EXIT

wget -qO "$TMP_DIR/$FILENAME" "$URL"
wget -qO "$TMP_DIR/$FILENAME.sha256" "$URL.sha256"
(cd "$TMP_DIR" && sha256sum --check --quiet "$FILENAME.sha256")

xz -d "$TMP_DIR/$FILENAME"
sudo install -m 0755 "$TMP_DIR/tea-${VERSION}-linux-${TARGET_ARCH}" "$INSTALL_DIR/tea"
