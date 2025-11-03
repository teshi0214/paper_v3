# Paper Writing Agent - ADK Deployment

論文作成エージェントシステムをGoogle Cloud Vertex AI Agent Engineにデプロイするためのガイドです。

## 🏗️ アーキテクチャ

このプロジェクトは、Google ADK (Agent Development Kit) を使用したマルチエージェントシステムです。

### エージェント構成

```
project_manager_agent (Root)
└── paper_coordinator
    ├── research_agent      # Web検索を実行
    ├── structure_agent     # 論文構成を計画
    ├── writing_agent       # 各セクションを執筆
    ├── citation_agent      # 引用文献を管理
    └── review_agent        # 品質チェック
```

## 📋 前提条件

### 1. Google Cloud環境
- Google Cloudプロジェクト
- 有効な課金アカウント
- 必要なAPI有効化:
  - Vertex AI API
  - Cloud Build API
  - Cloud Storage API

### 2. ローカル環境
- Python 3.10以上
- Google Cloud CLI (gcloud)
- ADK CLI

## 🚀 セットアップ

### 1. 依存関係のインストール

```bash
# 仮想環境の作成（推奨）
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt
```

### 2. 環境変数の設定

`.env`ファイルを確認し、必要に応じて編集:

```bash
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_CLOUD_STORAGE_BUCKET=your-bucket-name
STAGING_BUCKET=gs://your-bucket-name
GOOGLE_GENAI_USE_VERTEXAI="True"
```

### 3. Google Cloud認証

```bash
# gcloudで認証
gcloud auth login
gcloud auth application-default login

# プロジェクトを設定
gcloud config set project YOUR_PROJECT_ID
```

## 📦 デプロイ方法

### 方法1: ADK CLI を使用（推奨）

```bash
# デプロイスクリプトを実行
python deploy.py
```

### 方法2: Python SDKを使用

```bash
# SDKメソッドでデプロイ
python deploy.py --method sdk
```

### オプション

```bash
# カスタムエージェント名
python deploy.py --agent-name my-custom-agent

# 認証チェックをスキップ（既に認証済みの場合）
python deploy.py --skip-checks

# カスタムエージェントディレクトリ
python deploy.py --agent-dir /path/to/agents
```

## 🔍 デプロイ後の確認

### Agent Engineコンソールで確認

1. Google Cloud Consoleにアクセス
2. Vertex AI → Agent Engine に移動
3. デプロイされたエージェントを確認

URL: https://console.cloud.google.com/vertex-ai/agent-engine

### コマンドラインで確認

```bash
# デプロイされたエージェントをリスト
gcloud ai reasoning-engines list \
  --project=YOUR_PROJECT_ID \
  --location=us-central1
```

## 🧪 ローカルテスト

デプロイ前にローカルでテスト:

```bash
# ADK Webインターフェースで起動
adk web agents/

# またはCLIで実行
adk run agents/
```

## 📁 プロジェクト構造

```
paper_agent/
├── agents/                      # エージェントディレクトリ
│   ├── agent.py                # Root agent (project_manager)
│   ├── coordinator_agent/      # コーディネーター
│   ├── research_agent/         # リサーチ
│   ├── structure_agent/        # 構成計画
│   ├── writing_agent/          # 執筆
│   ├── citation_agent/         # 引用管理
│   ├── review_agent/           # レビュー
│   ├── csv_agent/              # CSVデータ処理
│   ├── requirements.txt        # エージェント依存関係
│   └── .env                    # 環境変数
├── deploy.py                   # デプロイスクリプト
├── requirements.txt            # プロジェクト依存関係
└── README.md                   # このファイル
```

## 🔧 トラブルシューティング

### 認証エラー

```bash
# 認証を再実行
gcloud auth login
gcloud auth application-default login
```

### API未有効化エラー

```bash
# 必要なAPIを手動で有効化
gcloud services enable aiplatform.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable storage.googleapis.com
```

### デプロイタイムアウト

- ネットワーク接続を確認
- Google Cloudのステータスページを確認
- `--skip-checks`オプションを使用して再試行

## 📚 参考資料

- [ADK Documentation](https://google.github.io/adk-docs/)
- [Vertex AI Agent Engine](https://cloud.google.com/vertex-ai/docs/agent-engine)
- [ADK GitHub Repository](https://github.com/google/adk-python)

## 📝 ライセンス

このプロジェクトはGoogle ADKを使用しています。
ADKのライセンスについては、[公式リポジトリ](https://github.com/google/adk-python)を参照してください。
