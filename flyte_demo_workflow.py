"""
Simple Flyte Demo Workflow for Domino DataLab
This demonstrates basic Flyte tasks and workflows including:
- Data processing
- Mathematical operations
- Workflow composition
"""

from flytekit import task, workflow
from typing import List, Tuple
import pandas as pd


@task
def generate_data(n_rows: int = 100) -> pd.DataFrame:
    """
    Generate sample data for demonstration.

    Args:
        n_rows: Number of rows to generate

    Returns:
        DataFrame with sample data
    """
    import numpy as np

    data = {
        'id': range(1, n_rows + 1),
        'value': np.random.randn(n_rows) * 10 + 50,
        'category': np.random.choice(['A', 'B', 'C'], n_rows)
    }

    df = pd.DataFrame(data)
    print(f"Generated {len(df)} rows of data")
    return df


@task
def process_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Process the data - calculate statistics by category.

    Args:
        df: Input DataFrame

    Returns:
        Processed DataFrame with aggregated statistics
    """
    # Calculate mean and std by category
    processed = df.groupby('category')['value'].agg(['mean', 'std', 'count']).reset_index()

    print(f"Processed data into {len(processed)} categories")
    print(processed)
    return processed


@task
def calculate_statistics(df: pd.DataFrame) -> Tuple[float, float, float]:
    """
    Calculate overall statistics from processed data.

    Args:
        df: Processed DataFrame

    Returns:
        Tuple of (overall_mean, max_std, total_count)
    """
    overall_mean = df['mean'].mean()
    max_std = df['std'].max()
    total_count = df['count'].sum()

    print(f"Overall Mean: {overall_mean:.2f}")
    print(f"Max Standard Deviation: {max_std:.2f}")
    print(f"Total Count: {total_count}")

    return overall_mean, max_std, float(total_count)


@task
def generate_report(stats: Tuple[float, float, float]) -> str:
    """
    Generate a simple report from statistics.

    Args:
        stats: Tuple of statistics (mean, max_std, total_count)

    Returns:
        Report string
    """
    overall_mean, max_std, total_count = stats

    report = f"""
    === Flyte Demo Report ===

    Overall Mean: {overall_mean:.2f}
    Maximum Standard Deviation: {max_std:.2f}
    Total Data Points: {int(total_count)}

    Status: Processing Complete ✓
    """

    print(report)
    return report


@workflow
def demo_workflow(n_rows: int = 100) -> str:
    """
    Main demo workflow that chains tasks together.

    Args:
        n_rows: Number of rows to generate in the dataset

    Returns:
        Final report string
    """
    # Generate data
    raw_data = generate_data(n_rows=n_rows)

    # Process the data
    processed_data = process_data(df=raw_data)

    # Calculate statistics
    stats = calculate_statistics(df=processed_data)

    # Generate final report
    report = generate_report(stats=stats)

    return report


if __name__ == "__main__":
    # Run the workflow locally
    print("Running Flyte Demo Workflow...")
    result = demo_workflow(n_rows=150)
    print("\nWorkflow completed successfully!")
    print(result)
