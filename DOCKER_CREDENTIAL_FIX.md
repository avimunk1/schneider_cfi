# Docker Credential Helper Fix (macOS)

## Issue

When running `docker compose up`, you see:
```
error getting credentials - err: exec: "docker-credential-desktop": executable file not found in $PATH
```

## Quick Fix (Option 1 - Recommended)

Temporarily disable the credential helper:

```bash
# Backup current config
cp ~/.docker/config.json ~/.docker/config.json.backup

# Edit Docker config
nano ~/.docker/config.json

# Change this line:
#   "credsStore": "desktop",
# To:
#   "credsStore": "",

# Or use sed:
sed -i.bak 's/"credsStore": "desktop"/"credsStore": ""/g' ~/.docker/config.json
```

Then try again:
```bash
docker compose up -d
```

##Fix (Option 2 - Symlink)

Create a symlink to the Docker credential helper:

```bash
sudo ln -s /Applications/Docker.app/Contents/Resources/bin/docker-credential-desktop /usr/local/bin/docker-credential-desktop
```

## Fix (Option 3 - Use docker-compose v2 directly)

Skip the credential store by pulling images first:

```bash
# Pull images manually (works without credential helper)
docker pull pgvector/pgvector:pg16
docker pull python:3.11-slim

# Then start services
docker compose up -d
```

## Verify Fix

```bash
docker compose up -d
# Should work without errors now
```

## Restore Original Config

If you used Option 1 and want to restore:

```bash
mv ~/.docker/config.json.backup ~/.docker/config.json
```

## Alternative: Update scripts to use workaround

Update scripts to set an empty credential store temporarily:

```bash
export DOCKER_CONFIG=~/.docker-temp
mkdir -p $DOCKER_CONFIG
echo '{"auths":{}}' > $DOCKER_CONFIG/config.json
docker compose up -d
```

---

**Note:** This is a common Docker Desktop issue on macOS. The credential helper path sometimes gets misconfigured after Docker updates.

