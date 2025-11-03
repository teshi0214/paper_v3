#!/bin/bash
# デプロイスクリプトの実行例

echo "========================================"
echo "Paper Writing Agent - デプロイ開始"
echo "========================================"
echo ""

# Step 1: Check deployment configuration
echo "Step 1: デプロイ設定の確認..."
python check_deployment.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ デプロイ設定に問題があります。"
    echo "   上記のエラーを修正してから再度実行してください。"
    exit 1
fi

echo ""
echo "✅ デプロイ設定の確認完了"
echo ""

# Step 2: Deploy to Agent Engine
echo "Step 2: Agent Engineへデプロイ中..."
echo ""
python deploy.py

if [ $? -eq 0 ]; then
    echo ""
    echo "========================================"
    echo "✅ デプロイ成功！"
    echo "========================================"
    echo ""
    echo "Agent Engineコンソールで確認:"
    echo "https://console.cloud.google.com/vertex-ai/agent-engine"
else
    echo ""
    echo "========================================"
    echo "❌ デプロイ失敗"
    echo "========================================"
    echo ""
    echo "トラブルシューティング:"
    echo "1. gcloud auth login を実行"
    echo "2. .env ファイルの設定を確認"
    echo "3. DEPLOYMENT.md を参照"
    exit 1
fi
