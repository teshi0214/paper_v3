"CSV Agent - CSV analysis tool provider."
from google.adk.agents import LlmAgent
import sys
import os
from typing import Optional

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from tools.csv_reader import read_csv_file, search_csv_content, analyze_correlation


def csv_tool(
    file_path_or_content: str,
    search_term: Optional[str] = None,
    max_rows: int = 100,
    analyze_column1: Optional[str] = None,
    analyze_column2: Optional[str] = None
) -> str:
    """
    Performs reading, searching, or correlation analysis on CSV data.
    
    Args:
        file_path_or_content: The file path or the raw CSV content itself.
        search_term: The keyword to search for.
        max_rows: The maximum number of rows to read.
        analyze_column1: The name of the first column for correlation analysis.
        analyze_column2: The name of the second column for correlation analysis.
    
    Returns:
        A summary of the result.
    """
    if analyze_column1 and analyze_column2:
        return analyze_correlation(file_path_or_content, analyze_column1, analyze_column2)

    if search_term:
        result = search_csv_content(file_path_or_content, search_term)
        if not result.get("success"):
            return f"Error: {result.get('error', 'Unknown error')}"
        
        summary = f"""
Search Term: {result['search_term']}
Matches Found: {result['total_matches']}

Matching Rows (up to 10):
"""
        for i, row in enumerate(result['matching_rows'][:10], 1):
            summary += f"\n{i}. {row}"
        return summary
    else:
        result = read_csv_file(file_path_or_content, max_rows)
        if not result.get("success"):
            return f"Error: {result.get('error', 'Unknown error')}"
        
        summary = f"""
CSV File: {result['file_name']}
Total Rows: {result['total_rows']}
Rows Read: {result['rows_returned']}
Columns: {', '.join(result['headers'])}

First 5 rows sample:
"""
        for i, row in enumerate(result['rows'][:5], 1):
            summary += f"\nRow {i}: {row}"
        return summary

# Root Agent Definition
root_agent = LlmAgent(
    name="csv_agent",
    model="gemini-2.0-flash-exp",
    description="Analyzes CSV data and performs statistical analysis like correlation.",
    instruction="""
    You are a CSV data analysis specialist.
    
    Your responsibility is to analyze CSV data when requested.
    
    Use the `csv_tool` to:
    1. Read CSV data
    2. Search for specific content
    3. Analyze correlation between columns
    
    When analyzing correlation:
    - Identify the two columns from the user's request
    - Use `analyze_column1` and `analyze_column2` parameters
    - Pass the CSV content to `file_path_or_content`
    - Report the correlation coefficient clearly
    """,
    tools=[
        csv_tool,
    ]
)