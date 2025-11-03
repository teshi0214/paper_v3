"""
Paper Agent System - Main Entry Point

学術論文作成のためのマルチエージェントシステム

使用方法:
    adk run main.py
    adk web agents/
"""

from agents.coordinator_agent.agent import root_agent as coordinator

# メインエージェントとしてコーディネーターをエクスポート
root_agent = coordinator

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║          Paper Agent System - 論文作成エージェント          ║
    ╚════════════════════════════════════════════════════════════╝
    
    このシステムは5つの専門エージェントで構成されています:
    
    1. 🔍 Research Agent    - Web検索とデータ分析
    2. 📋 Structure Agent   - 論文構成の計画
    3. ✍️  Writing Agent     - セクションの執筆
    4. 📚 Citation Agent    - 引用と参考文献の管理
    5. ✅ Review Agent      - 品質レビューと改善
    
    統括: 🎯 Coordinator Agent - プロセス全体の管理
    
    使用方法:
    ---------
    1. ADK Web UI: adk web agents/coordinator_agent
    2. ADK CLI:    adk run agents/coordinator_agent
    3. Python:     python main.py
    
    最初に、論文のトピックと要件を教えてください。
    例: "機械学習の最新トレンドについて、5000語の論文を作成してください"
    """)
