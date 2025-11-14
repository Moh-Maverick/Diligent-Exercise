import sqlite3
import pandas as pd
from pathlib import Path

# Configuration
DATABASE_FILE = "database/ecommerce.db"
SQL_FILE = "analysis_queries.sql"

def read_sql_queries(sql_file):
    """Read SQL queries from file, splitting by semicolons and comments"""
    with open(sql_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split by query delimiter (semicolon followed by newline or end of file)
    queries = []
    current_query = []
    current_comment = []
    
    lines = content.split('\n')
    
    for line in lines:
        stripped = line.strip()
        
        # Collect comments
        if stripped.startswith('--'):
            current_comment.append(stripped)
            continue
        
        # Skip empty lines
        if not stripped:
            continue
        
        current_query.append(line)
        
        # Check if line ends with semicolon (end of query)
        if stripped.endswith(';'):
            query_text = '\n'.join(current_query)
            comment_text = '\n'.join(current_comment) if current_comment else ''
            
            if query_text.strip():
                queries.append({
                    'comment': comment_text,
                    'query': query_text
                })
            
            current_query = []
            current_comment = []
    
    return queries

def format_output(df, query_num, comment):
    """Format and display query results"""
    print("\n" + "="*80)
    print(f"QUERY {query_num}")
    print("="*80)
    
    if comment:
        print("\nPurpose:")
        for line in comment.split('\n'):
            if line.strip().startswith('--'):
                # Remove comment markers and display
                clean_line = line.replace('--', '').strip()
                if clean_line:
                    print(f"  {clean_line}")
    
    print(f"\nResults ({len(df)} rows):")
    print("-"*80)
    
    # Display dataframe with proper formatting
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', 50)
    pd.set_option('display.float_format', lambda x: f'{x:,.2f}' if pd.notna(x) else '')
    
    print(df.to_string(index=False))
    
    # Show summary statistics for numeric columns
    numeric_cols = df.select_dtypes(include=['number']).columns
    if len(numeric_cols) > 0 and len(df) > 0:
        print("\nSummary Statistics:")
        print("-"*80)
        for col in numeric_cols:
            if df[col].dtype in ['int64', 'float64']:
                print(f"  {col}:")
                print(f"    Sum: {df[col].sum():,.2f}" if df[col].sum() != 0 else f"    Sum: {df[col].sum()}")
                print(f"    Avg: {df[col].mean():,.2f}" if df[col].mean() != 0 else f"    Avg: {df[col].mean()}")
                print(f"    Min: {df[col].min():,.2f}" if df[col].min() != 0 else f"    Min: {df[col].min()}")
                print(f"    Max: {df[col].max():,.2f}" if df[col].max() != 0 else f"    Max: {df[col].max()}")

def run_analysis():
    """Run all SQL queries and display results"""
    # Check if files exist
    if not Path(DATABASE_FILE).exists():
        print(f"❌ Error: Database file not found at {DATABASE_FILE}")
        return
    
    if not Path(SQL_FILE).exists():
        print(f"❌ Error: SQL file not found at {SQL_FILE}")
        return
    
    # Connect to database
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        print("="*80)
        print("E-COMMERCE DATA ANALYSIS")
        print("="*80)
        print(f"\nDatabase: {DATABASE_FILE}")
        print(f"SQL File: {SQL_FILE}\n")
        
        # Read queries from SQL file
        queries = read_sql_queries(SQL_FILE)
        
        if not queries:
            print("❌ No queries found in SQL file")
            return
        
        print(f"Found {len(queries)} queries to execute\n")
        
        # Execute each query
        for idx, query_data in enumerate(queries, 1):
            try:
                query = query_data['query']
                comment = query_data['comment']
                
                # Execute query and fetch results
                df = pd.read_sql_query(query, conn)
                
                # Display results
                format_output(df, idx, comment)
                
            except Exception as e:
                print(f"\n❌ Error executing Query {idx}:")
                print(f"   {str(e)}")
                print(f"\n   Query was:")
                print(f"   {query[:200]}..." if len(query) > 200 else f"   {query}")
                continue
        
        print("\n" + "="*80)
        print("✓ ANALYSIS COMPLETE")
        print("="*80)
        
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    # Check if pandas is available
    try:
        import pandas as pd
    except ImportError:
        print("❌ Error: pandas is required. Install it using: pip install pandas")
        exit(1)
    
    run_analysis()

