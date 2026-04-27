import cloudpickle
import os
import uuid

from typing import NamedTuple, Callable, Dict, List, Optional, Any

from cluster_pack import packaging, uploader


class SkeinConfig(NamedTuple):
    script: str
    files: Dict[str, str]
    env: Dict[str, str]


def build_with_func(
    func: Callable,
    args: Optional[List[Any]] = None,
    package_path: Optional[str] = None,
    additional_files: Optional[List[str]] = None,
    tmp_dir: str = packaging._get_tmp_dir(),
    log_level: str = "INFO",
    process_logs: Callable[[str], Any] = None,
    allow_large_pex: bool = False,
) -> SkeinConfig:
    """Build the skein config from provided a function

    The function is serialized and shipped to the container

    :param func: the function to execute remotely
    :param args: the function's arguments
    :param package_path: the path on distributed storage where to find the application package (pex)
    :param additional_files: additional files to ship to the cluster
    :param tmp_dir: a temp dir for local files
    :param log_level: default remote log level
    :param process_logs: hook with the local log path as a parameter,
                         can be used to uplaod the logs somewhere
    :param allow_large_pex: Creates a non-executable pex that will need to be unzipped to circumvent
                            python's limitation with zips > 2Gb. The file will need to be unzipped
                            and the entry point will be <output>/__main__.py
    :return: SkeinConfig
    """
    pass


def build(
    module_name: str,
    args: Optional[List[Any]] = None,
    package_path: Optional[str] = None,
    additional_files: Optional[List[str]] = None,
    tmp_dir: str = packaging._get_tmp_dir(),
    process_logs: Callable[[str], Any] = None,
    allow_large_pex: bool = False,
) -> SkeinConfig:
    """Build the skein config for a module to execute

    :param module_name: the module to execute remotely
    :param args: the module's cli arguments
    :param package_path: the path on distributed storage where to find the application package (pex)
    :param additional_files: additional files to ship to the cluster
    :param tmp_dir: a temp dir for local files
    :param process_logs: hook with the local log path as a parameter,
                         can be used to uplaod the logs somewhere
    :param allow_large_pex: Creates a non-executable pex that will need to be unzipped to circumvent
                            python's limitation with zips > 2Gb. The file will need to be unzipped
                            and the entry point will be <output>/__main__.py
    :return: SkeinConfig
    """
    pass


def _get_script(
    python_env_descriptor: packaging.PythonEnvDescription,
    module_name: str,
    args: Optional[List[Any]] = None,
) -> str:
    pass


def _get_files(
    python_env_descriptor: packaging.PythonEnvDescription,
    additional_files: Optional[List[str]] = None,
    tmp_dir: str = packaging._get_tmp_dir(),
) -> Dict[str, str]:
    pass
