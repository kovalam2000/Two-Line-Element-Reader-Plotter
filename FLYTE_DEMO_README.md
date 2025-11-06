# Flyte Demo Application for Domino DataLab

A simple demonstration of Flyte workflows showing basic task composition and data processing.

## Overview

This demo includes:
- **Data Generation**: Creates sample data with random values
- **Data Processing**: Aggregates data by categories
- **Statistics Calculation**: Computes overall metrics
- **Report Generation**: Produces a summary report

## Files

- `flyte_demo_workflow.py` - Main workflow with Flyte tasks
- `requirements.txt` - Python dependencies

## Setup in Domino DataLab

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Workflow Locally

```bash
python flyte_demo_workflow.py
```

This will execute the workflow locally and display the results.

### 3. Run with Flyte CLI (if available)

```bash
# Register the workflow with Flyte
pyflyte run flyte_demo_workflow.py demo_workflow --n_rows 150

# Or execute with different parameters
pyflyte run flyte_demo_workflow.py demo_workflow --n_rows 500
```

## Workflow Structure

```
demo_workflow
│
├── generate_data (creates sample DataFrame)
│   └── Returns: pd.DataFrame
│
├── process_data (aggregates by category)
│   └── Returns: pd.DataFrame
│
├── calculate_statistics (computes metrics)
│   └── Returns: Tuple[float, float, float]
│
└── generate_report (creates summary)
    └── Returns: str
```

## Customization

Modify the `n_rows` parameter to change the dataset size:

```python
result = demo_workflow(n_rows=1000)
```

## Expected Output

```
Running Flyte Demo Workflow...
Generated 150 rows of data
Processed data into 3 categories
Overall Mean: 50.23
Max Standard Deviation: 10.45
Total Count: 150

=== Flyte Demo Report ===

Overall Mean: 50.23
Maximum Standard Deviation: 10.45
Total Data Points: 150

Status: Processing Complete ✓
```

## Features Demonstrated

- **Task Definition**: Using `@task` decorator to define workflow steps
- **Workflow Composition**: Using `@workflow` decorator to chain tasks
- **Type Annotations**: Strong typing with pandas DataFrames and tuples
- **Data Flow**: Passing data between tasks
- **Local Execution**: Running workflows without a Flyte backend

## Next Steps

- Add more complex data transformations
- Integrate with actual data sources
- Add visualization tasks
- Deploy to a Flyte cluster for production use
