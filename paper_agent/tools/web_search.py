"""Web Search Tool for ADK Agents"""
from typing import Dict, Any, List
import json


def web_search_tool(query: str, max_results: int = 5) -> Dict[str, Any]:
    """
    Web検索を実行する（ADKのgoogle_searchツールのラッパー）
    
    Args:
        query: 検索クエリ
        max_results: 最大結果数
    
    Returns:
        検索結果の辞書
    """
    # この関数は実際にはADKのgoogle_searchツールと連携します
    # プレースホルダーとして構造を定義
    return {
        "query": query,
        "max_results": max_results,
        "note": "This will be replaced by ADK's google_search tool"
    }


def format_search_results(results: List[Dict]) -> str:
    """
    検索結果を読みやすい形式にフォーマット
    
    Args:
        results: 検索結果のリスト
    
    Returns:
        フォーマットされた文字列
    """
    formatted = []
    for i, result in enumerate(results, 1):
        formatted.append(f"\n{i}. {result.get('title', 'No title')}")
        formatted.append(f"   URL: {result.get('url', 'No URL')}")
        if 'snippet' in result:
            formatted.append(f"   Summary: {result['snippet']}")
    
    return "\n".join(formatted)
