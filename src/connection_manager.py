from netmiko import (
    BaseConnection,
    ConnectHandler,
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

class ConnectionManager:
    def __init__(self, device: dict[str, str | int]) -> None:
        self.device = device
        self.connection = None
        self.interfaces_list: list[dict[str, str]] = []
        self.interfaces_dict: dict[str, dict[str, str]] = {}
        self._cache: dict[str, int] = {}

    def get_connection(self) -> BaseConnection | None:
        try:
            if self.connection is None or not self.connection.is_alive():
                self.connection = ConnectHandler(**self.device)
            return self.connection
        except (NetmikoTimeoutException, NetmikoAuthenticationException) as e:
            print(f"[ERROR] SSH connection failed: {e}")
            self.connection = None
            self._cache = {}
            return None

    def get_version(self) -> str:
        conn = self.get_connection()
        if not conn:
            return ""
        output = str(conn.send_command(r"show version | include \*"))
        return output.split()[4]

    def get_model_number(self) -> str:
        conn = self.get_connection()
        if not conn:
            return ""
        output = str(conn.send_command(r"show version | include \*"))
        return output.split()[3]

    def get_interfaces(self):
        conn = self.get_connection()
        if not conn:
            return []
        
        ip_brief_output: list[dict[str, str]] = conn.send_command("show ip interface brief | include Ethernet", use_textfsm=True)
        status_output: list[dict[str, str]] = conn.send_command("show interfaces status", use_textfsm=True)

        self.interfaces_list.clear()
        self.interfaces_dict.clear()

        for ip_brief_raw, status_raw in zip(ip_brief_output, status_output):
            interface_name, ip_address, _, _ = ip_brief_raw.values()
            port, _, status, vlan_id, duplex_raw, speed, interface_speed, _ = status_raw.values()

            duplex = "auto"
            if "half" in duplex_raw:
                duplex = "half"
            elif "full" in duplex_raw:
                duplex = "full"

            speed = speed.replace("a-", "")
            interface_speed = interface_speed.replace("BaseTX", "")
            interface_id = port.split("/")[1]

            self.interfaces_list.append(
                {
                    "interface": interface_name,
                    "ip_address": ip_address,
                    "port": port,
                    "status": status,
                    "vlan_id": vlan_id,
                    "duplex": duplex,
                    "speed": speed,
                    "interface_speed": interface_speed,
                    "interface_id": interface_id
                }
            )

        self.interfaces_dict = {interface["port"]: interface for interface in self.interfaces_list}

        return self.interfaces_list

    def get_cpu_utilization(self):
        conn = self.get_connection()
        if not conn:
            return -1
        output = conn.send_command("show processes cpu | include one minute").split(";")
        return int(output[1].strip().split(":")[1].strip()[:-1])

    def get_memory_utilization(self):
        conn = self.get_connection()
        if not conn:
            return -1.0
        output = str(
            conn.send_command(
                "show memory statistics",
            )
        ).split(
            "\n"
        )[1]
        total, used, _, _, _ = map(int, output.split()[2:])
        return (used / total)*100

    def get_device_uptime(self):
        conn = self.get_connection()
        if not conn:
            return ""
        output = str(conn.send_command("show version | include uptime is"))
        uptime_index = output.find("uptime is")
        device_uptime = output[uptime_index + len("uptime is") + 1 :].strip()
        return device_uptime    

    def get_logs(self):
        conn = self.get_connection()
        if not conn:
            return []
        output = conn.send_command("show logging", use_textfsm=True)
        return output
