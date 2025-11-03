# 🚀 クイックスタートガイド

## デプロイ前のチェック

```bash
# 1. 依存関係のインストール
pip install -r requirements.txt

# 2. デプロイ設定の確認
python check_deployment.py
```

## デプロイ手順

### ステップ1: Google Cloud認証

```bash
# Google Cloudにログイン
gcloud auth login
gcloud auth application-default login

# プロジェクトを設定
gcloud config set project YOUR_PROJECT_ID
```

### ステップ2: デプロイ実行

```bash
# 標準デプロイ（ADK CLI使用）
python deploy.py

# または、Python SDK使用
python deploy.py --method sdk
```

### ステップ3: デプロイ確認

デプロイが成功すると、以下のような出力が表示されます：

```
============================================================
✅ Deployment completed successfully!
============================================================

Your agent is now deployed to Agent Engine.
Project: agent-vi-473112
Location: us-central1

You can manage your agents at:
https://console.cloud.google.com/vertex-ai/agent-engine
============================================================
```

## よくあるエラーと対処法

### エラー1: 認証エラー
```
✗ No active gcloud authentication found
```

**対処法:**
```bash
gcloud auth login
gcloud auth application-default login
```

### エラー2: API未有効化
```
✗ Failed to enable aiplatform.googleapis.com
```

**対処法:**
```bash
gcloud services enable aiplatform.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable storage.googleapis.com
```

### エラー3: 依存関係エラー
```
✗ google-adk - NOT INSTALLED
```

**対処法:**
```bash
pip install -r requirements.txt
```

## デプロイオプション

### カスタムエージェント名
```bash
python deploy.py --agent-name my-paper-agent
```

### 認証チェックスキップ
```bash
python deploy.py --skip-checks
```

### カスタムディレクトリ指定
```bash
python deploy.py --agent-dir /path/to/agents
```

## 次のステップ

1. **Agent Engineコンソールでエージェントを確認**
   - https://console.cloud.google.com/vertex-ai/agent-engine

2. **エージェントのテスト**
   ```bash
   # ローカルテスト
   adk web agents/
   ```

3. **ログの確認**
   ```bash
   gcloud logging read "resource.type=cloud_run_revision" --limit 50
   ```

## サポート

問題が発生した場合：
1. `check_deployment.py`を実行して設定を確認
2. READMEのトラブルシューティングセクションを参照
3. Google Cloud サポートに連絡
