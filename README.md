# 🎯 GitHub Webhook Test Repository  
*Testing ground for GitHub webhook events - the trigger for your webhook monitor.*

---

## 📌 Purpose  
This repository generates **real GitHub webhook events** to test your webhook monitor.  
Push commits, create PRs, and watch the magic happen! ✨

---

## ⚙️ Quick Setup  

### 1. Configure Webhook  
1. Go to **Settings → Webhooks → Add webhook**  
2. **Payload URL:** `https://your-webhook-monitor.com/webhook`  
3. **Content type:** `application/json`  
4. **Events:** Select **Push** and **Pull requests**  
5. Save webhook ✅

### 2. Test Events  
```bash
# Push to trigger webhook
echo "Test change" >> README.md
git add .
git commit -m "Test webhook trigger"
git push origin main
```

---

## 🧪 Events You Can Test  

### 🔄 **Push Events**
- Push to `main` → triggers webhook  
- Push to any branch → webhook fires  
- Each commit = new webhook payload

### 📝 **Pull Request Events**  
- Open a PR → `pull_request.opened`  
- Close a PR → `pull_request.closed`  
- Merge a PR → generates merge event

---

## 📁 What's Inside  
```
action-repo/
├── .github/
│   └── workflows/
│       └── test-webhook.yml    # GitHub Action for testing
├── test_webhook.py             # Manual webhook tester
├── sample_code.py              # Sample files for commits
├── data.json                   # Sample data file
└── README.md                   # This file
```

---

## 🚀 Testing Workflow  

1. **Make a change** to any file in this repo  
2. **Commit & push** to main branch  
3. **Check your webhook monitor** → should show new PUSH event  
4. **Open a PR** → should trigger PULL_REQUEST event  
5. **Merge the PR** → bonus MERGE event! 🏆

---

## 📬 Main Project  
This is the **testing repo**. The main webhook monitor is here:  
👉 **[webhook-repo](https://github.com/Laxmikant2002/webhook-repo)**

---

## 🧠 Pro Tips  
- Use different branch names to test various scenarios  
- Create PRs from feature branches to main  
- Check your webhook monitor UI for real-time updates  
- Events should appear within 15 seconds ⚡

---

*Keep pushing, keep testing! 🚀*

After setting up the webhook, you can:

1. Push a commit to see PUSH events
2. Create a pull request to see PULL_REQUEST events
3. Use GitHub's "Test webhook" button for ping events

Check your webhook monitor dashboard to see the events appear in real-time!
