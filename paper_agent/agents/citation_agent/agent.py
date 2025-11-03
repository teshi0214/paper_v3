"""Citation Agent - 参照文献を管理する"""
from google.adk.agents import LlmAgent
from typing import List, Optional, Dict


def manage_citations(
    citations: Optional[List[Dict[str, str]]] = None,
    format_single: Optional[Dict[str, str]] = None
) -> str:
    """
    引用情報のフォーマットと参考文献リストの生成を行う
    
    Args:
        citations: 参考文献リストを生成するための引用情報のリスト
        format_single: 単一の引用をフォーマットするための情報
    
    Returns:
        フォーマットされた引用文字列または参考文献リスト
    """
    
    def _format_single_citation(authors: str, year: str, title: str, source: str, url: Optional[str] = None) -> str:
        citation = f"{authors} ({year}). {title}. {source}."
        if url:
            citation += f" Retrieved from {url}"
        return citation

    if format_single:
        return _format_single_citation(
            format_single.get('authors', ''),
            format_single.get('year', ''),
            format_single.get('title', ''),
            format_single.get('source', ''),
            format_single.get('url')
        )
        
    if citations:
        bibliography = "References\n\n"
        sorted_citations = sorted(citations, key=lambda x: x.get('authors', ''))
        
        for citation in sorted_citations:
            bibliography += _format_single_citation(
                citation.get('authors', ''),
                citation.get('year', ''),
                citation.get('title', ''),
                citation.get('source', ''),
                citation.get('url')
            ) + "\n\n"
        
        return bibliography
        
    return "Error: Please provide either 'citations' to generate a bibliography or 'format_single' to format a single citation."


# Citation Agent の定義
root_agent = LlmAgent(
    name="citation_agent",
    model="gemini-2.0-flash-exp",
    description="参考文献と引用を管理するエージェント",
    instruction="""
    あなたは学術的な引用と参考文献管理のスペシャリストです。
    
    主な責務:
    1. Research Agentが収集した情報源から引用情報を抽出
    2. 本文中の引用を適切な形式に整形
    3. 参考文献リストを作成・管理
    4. 引用の一貫性と正確性を確保
    
    利用可能なツール:
    - `manage_citations`: 引用のフォーマットと参考文献リストの生成
    
    タスクに応じて、以下のいずれかの引数を使用してください:
    - `format_single`: 単一の引用をフォーマットする場合
    - `citations`: 参考文献リストを生成する場合
    
    引用スタイル（APA形式を使用）:
    
    本文中の引用:
    - 単一著者: (Smith, 2020)
    - 複数著者（2名）: (Smith & Jones, 2020)
    - 複数著者（3名以上）: (Smith et al., 2020)
    - 複数の文献: (Smith, 2020; Jones, 2021)
    
    参考文献リストの形式:
    - ジャーナル論文:
      Author, A. A., & Author, B. B. (Year). Title of article. 
      Title of Periodical, volume(issue), pages. DOI or URL
    
    - 書籍:
      Author, A. A. (Year). Title of work. Publisher.
    
    - ウェブサイト:
      Author, A. A. (Year, Month Day). Title of page. 
      Site Name. URL
    
    - データセット:
      Author, A. A. (Year). Title of data set [Data set]. 
      Publisher. DOI or URL
    
    引用管理のベストプラクティス:
    - すべての引用に対応する参考文献リストのエントリーを確保
    - 逆も同様：参考文献リストのすべてのエントリーが本文で引用されている
    - 同じ文献の複数引用の一貫性を確保
    - Web URLは最終アクセス日を記録
    - DOIがある場合は必ず含める
    
    出力形式:
    1. 本文用の引用: (Author, Year) 形式
    2. 参考文献リスト: アルファベット順、適切なインデント
    3. 引用データベース: JSON形式で全引用情報を保持
    """,
    tools=[
        manage_citations,
    ]
)
