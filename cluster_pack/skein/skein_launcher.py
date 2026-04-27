import fire
import getpass
import logging
import os
import skein
import tempfile
import time

from typing import Dict, Optional, List, Callable, Any

from cluster_pack.skein import skein_config_builder
from cluster_pack import filesystem
from cluster_pack.settings import _get_current_user

logger = logging.getLogger(__name__)


def submit(
    skein_client: skein.Client,
    module_name: str,
    args: Optional[List[str]] = None,
    name: str = "skein_launcher",
    num_cores: int = 1,
    memory: str = "1 GiB",
    package_path: Optional[str] = None,
    hadoop_file_systems: Optional[List[str]] = None,
    queue: Optional[str] = None,
    env_vars: Optional[Dict[str, str]] = None,
    additional_files: Optional[List[str]] = None,
    node_label: Optional[str] = None,
    num_containers: int = 1,
    user: Optional[str] = None,
    acquire_map_reduce_delegation_token: bool = False,
    pre_script_hook: Optional[str] = None,
    max_attempts: int = 1,
    max_restarts: int = 0,
    process_logs: Callable[[str], Any] = None,
    allow_large_pex: bool = False,
) -> str:
    """Execute a python module in a skein container

    :param skein_client: skein.Client to use
    :param module_name: the module to execute remotely
    :param args: the module's cli arguments
    :param name: skein's application name
    :param num_cores: number of reserved vcore on yarn
    :param memory: memory of yarn container
    :param package_path: path on distributed storage where to find the application package (pex)
    :param hadoop_file_systems: hadoop delegation token to aqcuire
    :param queue: yarn queue
    :param env_vars: env variables for the container
    :param additional_files: additional files to ship to the container
    :param node_label: label of the hadoop node to be scheduled
    :param num_containers: if you want to run the exact same script on more than one container
    :param user: user to run with (for impersonation)
    :param acquire_map_reduce_delegation_token: if you want to ask an additional mapred delegation
                                                token
    :param pre_script_hook: script to be executed before python is invoked
    :param max_attempts: max attemps submission attemps of application master
    :param max_restarts: maximum number of restarts allowed for the service
    :param process_logs: hook with the local log path as a parameter,
                         can be used to uplaod the logs somewhere
    :param allow_large_pex: Creates a non-executable pex that will need to be unzipped to circumvent
                            python's limitation with zips > 2Gb. The file will need to be unzipped
                            and the entry point will be <output>/__main__.py
    :return: SkeinConfig
    """
    pass


def submit_func(
    skein_client: skein.Client,
    func: Callable,
    args: Optional[List[Any]] = None,
    name: str = "skein_launcher",
    num_cores: int = 1,
    memory: str = "1 GiB",
    package_path: Optional[str] = None,
    hadoop_file_systems: Optional[List[str]] = None,
    queue: Optional[str] = None,
    env_vars: Optional[Dict[str, str]] = None,
    additional_files: Optional[List[str]] = None,
    node_label: Optional[str] = None,
    num_containers: int = 1,
    user: Optional[str] = None,
    acquire_map_reduce_delegation_token: bool = False,
    pre_script_hook: Optional[str] = None,
    max_attempts: int = 1,
    max_restarts: int = 0,
    process_logs: Callable[[str], Any] = None,
    allow_large_pex: bool = False,
) -> str:
    """Submit a function in a skein container

    :param skein_client: skein.Client to use
    :param func: the function to execute remotely
    :param args: the module's cli arguments
    :param name: skein's application name
    :param num_cores: number of reserved vcore on yarn
    :param memory: memory of yarn container
    :param package_path: path on distributed storage where to find the application package (pex)
    :param hadoop_file_systems: hadoop delegation token to aqcuire
    :param queue: yarn queue
    :param env_vars: env variables for the container
    :param additional_files: additional files to ship to the container
    :param node_label: label of the hadoop node to be scheduled
    :param num_containers: if you want to run the exact same script on more than one container
    :param user: user to run with (for impersonation)
    :param acquire_map_reduce_delegation_token: if you want to ask an additional mapred delegation
                                                token
    :param pre_script_hook: script to be executed before python is invoked
    :param max_attempts: max attemps submission attemps of application master
    :param max_restarts: maximum number of restarts allowed for the service
    :param process_logs: hook with the local log path as a parameter,
                         can be used to uplaod the logs somewhere
    :param allow_large_pex: Creates a non-executable pex that will need to be unzipped to circumvent
                            python's limitation with zips > 2Gb. The file will need to be unzipped
                            and the entry point will be <output>/__main__.py
    :return: SkeinConfig
    """
    pass


def _submit(
    skein_client: skein.Client,
    skein_config: skein_config_builder.SkeinConfig,
    name: str,
    num_cores: int,
    memory: str,
    hadoop_file_systems: Optional[List[str]],
    queue: Optional[str],
    env_vars: Optional[Dict[str, str]],
    node_label: Optional[str],
    num_containers: int,
    user: Optional[str],
    acquire_map_reduce_delegation_token: bool,
    pre_script_hook: Optional[str],
    max_attempts: int,
    max_restarts: int,
) -> str:
    pass


def _get_kerberos_ticket_path() -> Optional[str]:
    pass


def upload_logs_to_hdfs(path_on_hdfs: str, local_log_path: str) -> None:
    pass


def get_application_logs(
    client: skein.Client,
    app_id: str,
    wait_for_nb_logs: Optional[int] = None,
    log_tries: int = 15,
) -> Optional[skein.model.ApplicationLogs]:
    pass


def wait_for_finished(
    client: skein.Client, app_id: str, poll_every_secs: int = 5
) -> bool:
    pass


def _format_app_report(report: skein.model.ApplicationReport) -> str:
    pass


if __name__ == "__main__":
    fire.Fire()
