import socket
from ansys.workbench.core import connect_workbench
from config import WB_HOST, WB_PORT, WB_SECURITY


def _check_port_open(host: str, port: int, timeout: float = 2.0) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def get_workbench_client():
    if not WB_PORT:
        raise RuntimeError(
            "WB_PORT is empty.\n"
            "Please:\n"
            "1) Open Ansys Workbench manually\n"
            "2) Run StartServer() in Workbench Command Window\n"
            "3) Set WB_PORT to the returned port\n"
            "Then rerun Python."
        )

    port = int(WB_PORT)

    if not _check_port_open(WB_HOST, port):
        raise RuntimeError(
            f"Workbench server is not listening on {WB_HOST}:{port}.\n"
            f"Please:\n"
            f"1) Keep Workbench open\n"
            f"2) Run StartServer() again in Workbench Command Window\n"
            f"3) Copy the NEW returned port\n"
            f"4) Set it in PowerShell, for example:\n"
            f'   $env:WB_PORT="NEW_PORT"'
        )

    print(f"Connecting to existing Workbench server at {WB_HOST}:{port} with security='{WB_SECURITY}'")
    return connect_workbench(host=WB_HOST, port=port, security=WB_SECURITY)


def create_static_structural_system(wb):
    script = r'''
import json
sys_name = GetTemplate(TemplateName="Static Structural", Solver="ANSYS").CreateSystem().Name
wb_script_result = json.dumps(sys_name)
'''
    sys_name = wb.run_script_string(script, log_level="info")
    sys_name = str(sys_name).strip().strip('"')
    print(f"Created Workbench system: {sys_name}")
    return sys_name


def start_mechanical_service(wb, system_name: str):
    port = wb.start_mechanical_server(system_name=system_name)
    print(f"Started Mechanical server on port={port} for system={system_name}")
    return port