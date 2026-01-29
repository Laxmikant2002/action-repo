# Action Repo - Webhook Testing

This repository is used to test GitHub webhooks for the TechStaX Developer Assessment.

## Webhook Setup

1. Go to Settings → Webhooks → Add webhook
2. Payload URL: `https://your-webhook-app.herokuapp.com/webhook`
3. Content type: `application/json`
4. Secret: [Your webhook secret from webhook-repo]
5. Events: Select "Push", "Pull requests", and "Releases"

## Testing Webhooks

### Push Events

- Edit any file and push to trigger PUSH events
- Create new branches and push

### Pull Request Events

- Create a pull request to trigger PULL_REQUEST events
- Merge a pull request to trigger MERGE detection

### Release Events (Optional)

- Create a release to trigger RELEASE events

## Sample Files

This repo contains sample files to demonstrate webhook functionality:

- `sample_code.py` - Python code sample
- `data.json` - Sample data file
- `README.md` - This documentation

## Usage

1. Configure webhook in GitHub Settings
2. Make changes and push to trigger events
3. Check your webhook receiver application for incoming events
