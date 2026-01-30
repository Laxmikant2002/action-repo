# Action Repo - GitHub Webhook Testing

This repository is designed to test GitHub webhooks for the [GitHub Webhook Monitor](../webhook-repo/) project.

## Purpose

This repo contains GitHub Actions workflows that trigger various webhook events (push, pull request) to test your webhook endpoint. When you configure this repository's webhooks to point to your webhook monitor, you can generate real webhook payloads for testing.

## Setup

1. **Fork or clone this repository**
2. **Configure webhook** in repository settings:
   - Go to Settings → Webhooks → Add webhook
   - Payload URL: `https://your-webhook-monitor.com/webhook`
   - Content type: `application/json`
   - Secret: Your webhook secret
   - Events: Select "Push", "Pull requests", "Pings"

3. **Trigger events** by:
   - Pushing commits to `main` or `develop` branches
   - Opening/closing pull requests
   - The workflow will run and trigger webhooks

## Events Tested

- **Push Events**: Triggered on commits to main/develop branches
- **Pull Request Events**: Triggered when PRs are opened/closed
- **Ping Events**: Manual webhook testing

## Usage

After setting up the webhook, you can:

1. Push a commit to see PUSH events
2. Create a pull request to see PULL_REQUEST events
3. Use GitHub's "Test webhook" button for ping events

Check your webhook monitor dashboard to see the events appear in real-time!
