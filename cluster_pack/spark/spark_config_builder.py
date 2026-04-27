import os
import logging
from pyspark.sql import SparkSession

from cluster_pack import packaging, get_pyenv_usage_from_archive

from typing import Dict, Optional, Any

_logger = logging.getLogger(__name__)


def add_packaged_environment(ssb: SparkSession.Builder, archive: str) -> None:
    pass


def add_editable_requirements(ssb: SparkSession.Builder) -> None:
    pass


def add_s3_params(ssb: SparkSession.Builder, fs_args: Optional[Dict[str, Any]] = None) -> None:
    pass


def _add_archive(ssb: SparkSession.Builder, path: str) -> None:
    pass


def _get_value(ssb: SparkSession.Builder, key: str) -> Optional[str]:
    pass


def _add_or_merge(ssb: SparkSession.Builder, key: str, value: str) -> None:
    pass


# https://hadoop.apache.org/docs/current/hadoop-aws/tools/hadoop-aws/index.html#How_S3A_writes_data_to_S3
# Hadoop uses s3a where aws seems to use S3 now
# See https://github.com/dask/s3fs/pull/269 for s3fs
def _make_path_hadoop_compatible(path: str) -> str:
    pass
