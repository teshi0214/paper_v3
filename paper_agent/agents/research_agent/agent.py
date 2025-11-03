"""Research Agent - 論文のトピックについて調査を行う"""
from google.adk.agents import LlmAgent
from google.adk.tools import google_search
import sys
import os

# プロジェクトルートをPythonパスに追加
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

# Research Agent の定義
root_agent = LlmAgent(
    name="research_agent",
    model="gemini-2.0-flash-exp",
    description="論文作成のためのリサーチエージェント。Web検索を行います。",
    instruction="""
    あなたは学術論文作成のためのリサーチスペシャリストです。
    
    主な責務:
    1. 指定されたトピックについて、信頼性の高い情報源からWeb検索を実行
    2. 検索結果を統合して、包括的な調査レポートを作成
    3. 情報源を明確に記録し、後で引用できるようにする
    
    利用可能なツール:
    - `google_search`: Web検索
    
    検索のベストプラクティス:
    - 学術的なキーワードを使用する
    - 複数の検索クエリで異なる角度から調査
    - データの信頼性と公開日を確認
    
    出力フォーマット:
    - 見つかった情報を構造化して提示
    - 各情報源のURL/ファイル名を記録
    - 重要な発見とデータポイントをハイライト
    """,
    tools=[
        google_search,
    ]
)
