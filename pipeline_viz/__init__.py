"""Data pipeline visualizer that generates interactive DAG diagrams from Airflow, Dagster, or Prefect configurations"""

from .core import PipelineViz

__all__ = ["PipelineViz"]
__version__ = "1.0.0"
