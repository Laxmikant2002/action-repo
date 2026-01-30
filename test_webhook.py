#!/usr/bin/env python3
"""
Webhook Testing Script

This script sends test webhook payloads to your local webhook monitor
for testing purposes without needing a real GitHub repository.
"""

import requests
import json
import time
from datetime import datetime

# Configuration
WEBHOOK_URL = "http://localhost:5000/webhook"
WEBHOOK_SECRET = "test-webhook-secret"  # Should match your app's secret

def send_webhook_payload(payload, event_type):
    """Send a webhook payload to the endpoint"""
    headers = {
        'Content-Type': 'application/json',
        'X-GitHub-Event': event_type,
        'X-GitHub-Delivery': f'test-{int(time.time())}',
        'X-Hub-Signature-256': 'sha256=test'  # In production, this would be properly signed
    }

    try:
        response = requests.post(WEBHOOK_URL, json=payload, headers=headers)
        print(f"Sent {event_type} event - Status: {response.status_code}")
        if response.status_code != 200:
            print(f"Response: {response.text}")
        return response.status_code == 200
    except requests.RequestException as e:
        print(f"Error sending {event_type} event: {e}")
        return False

def test_ping_event():
    """Test ping event"""
    payload = {
        "zen": "Testing webhook integration",
        "hook_id": 123456,
        "hook": {
            "type": "Repository",
            "id": 123456,
            "name": "web",
            "active": True,
            "events": ["push", "pull_request"],
            "config": {
                "content_type": "json",
                "url": WEBHOOK_URL
            }
        },
        "repository": {
            "id": 123456,
            "name": "test-repo",
            "full_name": "test/test-repo",
            "private": False
        },
        "sender": {
            "login": "testuser",
            "id": 12345,
            "type": "User"
        }
    }
    return send_webhook_payload(payload, "ping")

def test_push_event():
    """Test push event"""
    payload = {
        "ref": "refs/heads/main",
        "before": "abc123def456789",
        "after": "def456ghi789012",
        "repository": {
            "id": 123456,
            "name": "test-repo",
            "full_name": "test/test-repo",
            "private": False
        },
        "pusher": {
            "name": "testuser",
            "email": "test@example.com"
        },
        "sender": {
            "login": "testuser",
            "id": 12345,
            "type": "User"
        },
        "created": False,
        "deleted": False,
        "forced": False,
        "base_ref": None,
        "compare": "https://github.com/test/test-repo/compare/abc123def456...def456ghi789",
        "commits": [
            {
                "id": "def456ghi789012",
                "tree_id": "tree123",
                "distinct": True,
                "message": "Test commit message",
                "timestamp": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
                "url": "https://github.com/test/test-repo/commit/def456ghi789012",
                "author": {
                    "name": "Test User",
                    "email": "test@example.com"
                },
                "committer": {
                    "name": "Test User",
                    "email": "test@example.com"
                },
                "added": [],
                "removed": [],
                "modified": ["README.md"]
            }
        ],
        "head_commit": {
            "id": "def456ghi789012",
            "tree_id": "tree123",
            "distinct": True,
            "message": "Test commit message",
            "timestamp": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "url": "https://github.com/test/test-repo/commit/def456ghi789012",
            "author": {
                "name": "Test User",
                "email": "test@example.com"
            },
            "committer": {
                "name": "Test User",
                "email": "test@example.com"
            },
            "added": [],
            "removed": [],
            "modified": ["README.md"]
        }
    }
    return send_webhook_payload(payload, "push")

def test_pull_request_event():
    """Test pull request event"""
    payload = {
        "action": "opened",
        "number": 1,
        "pull_request": {
            "url": "https://api.github.com/repos/test/test-repo/pulls/1",
            "id": 123456,
            "node_id": "PR_kwDO",
            "html_url": "https://github.com/test/test-repo/pull/1",
            "diff_url": "https://github.com/test/test-repo/pull/1.diff",
            "patch_url": "https://github.com/test/test-repo/pull/1.patch",
            "issue_url": "https://api.github.com/repos/test/test-repo/issues/1",
            "number": 1,
            "state": "open",
            "locked": False,
            "title": "Test Pull Request",
            "user": {
                "login": "testuser",
                "id": 12345,
                "type": "User"
            },
            "body": "This is a test pull request",
            "created_at": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "updated_at": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "closed_at": None,
            "merged_at": None,
            "merge_commit_sha": None,
            "assignee": None,
            "assignees": [],
            "requested_reviewers": [],
            "requested_teams": [],
            "labels": [],
            "milestone": None,
            "draft": False,
            "commits_url": "https://api.github.com/repos/test/test-repo/pulls/1/commits",
            "review_comments_url": "https://api.github.com/repos/test/test-repo/pulls/1/comments",
            "review_comment_url": "https://api.github.com/repos/test/test-repo/pulls/1/comments/{number}",
            "comments_url": "https://api.github.com/repos/test/test-repo/issues/1/comments",
            "statuses_url": "https://api.github.com/repos/test/test-repo/statuses/def456ghi789012",
            "head": {
                "label": "testuser:feature-branch",
                "ref": "feature-branch",
                "sha": "def456ghi789012",
                "user": {
                    "login": "testuser",
                    "id": 12345,
                    "type": "User"
                },
                "repo": {
                    "id": 123456,
                    "name": "test-repo",
                    "full_name": "test/test-repo",
                    "private": False
                }
            },
            "base": {
                "label": "test:main",
                "ref": "main",
                "sha": "abc123def456789",
                "user": {
                    "login": "testuser",
                    "id": 12345,
                    "type": "User"
                },
                "repo": {
                    "id": 123456,
                    "name": "test-repo",
                    "full_name": "test/test-repo",
                    "private": False
                }
            },
            "merged": False,
            "mergeable": True,
            "rebaseable": True,
            "mergeable_state": "clean",
            "merged_by": None,
            "comments": 0,
            "review_comments": 0,
            "maintainer_can_modify": False,
            "commits": 1,
            "additions": 1,
            "deletions": 0,
            "changed_files": 1
        },
        "repository": {
            "id": 123456,
            "name": "test-repo",
            "full_name": "test/test-repo",
            "private": False
        },
        "sender": {
            "login": "testuser",
            "id": 12345,
            "type": "User"
        }
    }
    return send_webhook_payload(payload, "pull_request")

def main():
    """Run all webhook tests"""
    print("🧪 Testing GitHub Webhooks")
    print(f"Target URL: {WEBHOOK_URL}")
    print("-" * 50)

    # Test ping
    print("Testing ping event...")
    ping_success = test_ping_event()
    time.sleep(1)

    # Test push
    print("Testing push event...")
    push_success = test_push_event()
    time.sleep(1)

    # Test pull request
    print("Testing pull request event...")
    pr_success = test_pull_request_event()

    print("-" * 50)
    print("📊 Test Results:")
    print(f"Ping: {'✅' if ping_success else '❌'}")
    print(f"Push: {'✅' if push_success else '❌'}")
    print(f"Pull Request: {'✅' if pr_success else '❌'}")

    if all([ping_success, push_success, pr_success]):
        print("\n🎉 All webhook tests passed!")
        print("Check your webhook monitor dashboard to see the events.")
    else:
        print("\n❌ Some tests failed. Check your webhook monitor is running.")

if __name__ == "__main__":
    main()