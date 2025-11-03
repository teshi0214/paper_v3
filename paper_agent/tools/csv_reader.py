"""CSV Reader Tool for ADK Agents"""
import csv
import os
import io
import numpy
from typing import List, Dict, Any
from pathlib import Path

def _process_csv_stream(stream, max_rows: int) -> Dict[str, Any]:
    """Helper function to process a CSV stream."""
    reader = csv.DictReader(stream)
    headers = reader.fieldnames or []
    rows = []
    
    for i, row in enumerate(reader):
        if i >= max_rows:
            break
        rows.append(dict(row))
    
    # This is tricky for a stream, we might not have a full count
    # For now, we'll just count what we've read if it's a stream
    total_rows = len(rows) # This is an approximation for streams

    return {
        "success": True,
        "headers": list(headers),
        "rows": rows,
        "total_rows": total_rows,
        "rows_returned": len(rows),
    }

def read_csv_file(file_path_or_content: str, max_rows: int = 100) -> Dict[str, Any]:
    """
    Reads CSV data from a file path or a raw string content.
    
    Args:
        file_path_or_content: The file path to the CSV file or the raw CSV content as a string.
        max_rows: The maximum number of rows to read (default: 100).
    
    Returns:
        A dictionary containing the CSV data or an error.
    """
    try:
        if os.path.exists(file_path_or_content):
            with open(file_path_or_content, 'r', encoding='utf-8') as f:
                # Get total rows accurately from file
                f.seek(0)
                total_rows = sum(1 for _ in f) - 1
                f.seek(0)
                result = _process_csv_stream(f, max_rows)
                result["total_rows"] = total_rows
                result["file_name"] = Path(file_path_or_content).name
                return result
        else:
            # Treat as raw content
            content = file_path_or_content
            if content.startswith('"') and content.endswith('"'):
                content = content[1:-1]
            
            # Also remove any escaped quotes at the very beginning and end
            if content.startswith('\"') and content.endswith('\"'):
                content = content[2:-2]

            stream = io.StringIO(content)
            result = _process_csv_stream(stream, max_rows)
            result["file_name"] = "raw_content.csv"
            return result
            
    except Exception as e:
        return {
            "error": f"Error reading or processing CSV data: {str(e)}",
            "success": False
        }

def search_csv_content(
    file_path_or_content: str, 
    search_term: str, 
    columns: List[str] = None
) -> Dict[str, Any]:
    """
    Searches within CSV data from a file path or a raw string content.
    
    Args:
        file_path_or_content: The file path or the raw CSV content.
        search_term: The keyword to search for.
        columns: The columns to search within (if None, searches all).
    
    Returns:
        A dictionary containing matching rows and metadata.
    """
    try:
        result = read_csv_file(file_path_or_content, max_rows=10000) # Read more rows for searching
        
        if not result.get("success"):
            return result
        
        search_term_lower = search_term.lower()
        matching_rows = []
        
        for row in result["rows"]:
            search_columns = columns if columns else row.keys()
            
            for col in search_columns:
                if col in row and str(row[col]) and search_term_lower in str(row[col]).lower():
                    matching_rows.append(row)
                    break
        
        return {
            "success": True,
            "search_term": search_term,
            "matching_rows": matching_rows,
            "total_matches": len(matching_rows),
            "file_name": result.get("file_name", "raw_content.csv")
        }
        
    except Exception as e:
        return {
            "error": f"Error searching CSV: {str(e)}",
            "success": False
        }

def analyze_correlation(
    file_path_or_content: str,
    column1: str,
    column2: str
) -> str:
    """
    Analyzes the correlation between two columns in a CSV dataset.
    
    Args:
        file_path_or_content: The file path or the raw CSV content.
        column1: The name of the first column.
        column2: The name of the second column.
        
    Returns:
        A string describing the correlation.
    """
    try:
        data = read_csv_file(file_path_or_content, max_rows=100000) # Read all data for analysis
        if not data.get("success"):
            return f"Error reading data: {data.get('error')}"

        if column1 not in data["headers"] or column2 not in data["headers"]:
            return f"Error: One or both columns ('{column1}', '{column2}') not found in the data. Available columns: {data['headers']}"

        col1_data = [float(row[column1]) for row in data["rows"] if row.get(column1)]
        col2_data = [float(row[column2]) for row in data["rows"] if row.get(column2)]

        if len(col1_data) != len(col2_data) or len(col1_data) < 2:
            return "Error: Not enough valid data to calculate correlation. Ensure columns contain numeric data."

        correlation_matrix = numpy.corrcoef(col1_data, col2_data)
        correlation = correlation_matrix[0, 1]

        return f"The Pearson correlation coefficient between '{column1}' and '{column2}' is {correlation:.4f}."

    except Exception as e:
        return f"An error occurred during correlation analysis: {str(e)}"
