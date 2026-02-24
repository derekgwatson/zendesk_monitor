# Zendesk User Suspension Monitor

## Problem

A specific Zendesk user keeps getting suspended (likely by Zendesk's spam detection), which causes their legitimate emails to land in the suspended tickets view instead of creating proper tickets.

## Solution

A simple Python script that polls the Zendesk API on a schedule, checks if the user is suspended, and automatically unsuspends them.

## Deployment

- **Server:** Digital Ocean work droplet (`do-work` / 206.189.234.68)
- **Location:** `/opt/zendesk_monitor`
- **Runs as:** systemd service `zendesk-monitor`

## Useful commands

```bash
# Check service status
sudo systemctl status zendesk-monitor

# View logs
journalctl -u zendesk-monitor -f

# Restart
sudo systemctl restart zendesk-monitor

# Run manually
cd /opt/zendesk_monitor && .venv/bin/python3 monitor.py
```

## Configuration

Copy `.env.example` to `.env` and fill in:

- `ZENDESK_SUBDOMAIN` — your Zendesk subdomain
- `ZENDESK_EMAIL` — email of the API user
- `ZENDESK_API_TOKEN` — Zendesk API token
- `ZENDESK_USER_ID` — numeric ID of the user to monitor
- `CHECK_INTERVAL` — polling interval in seconds (default 300)
