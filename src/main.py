from flask import Flask, render_template, jsonify
from connection_manager import ConnectionManager

app = Flask(__name__, template_folder="../templates", static_folder="../static")

device: dict[str, str | int] = {
    "device_type": "cisco_ios",
    "host": "192.168.1.163",
    "username": "admin",
    "password": "admin",
    "port": 22,
}

switch = ConnectionManager(device)

STROKE_NUMBER = 150

def calculate_stroke_offset(num_in_percent: float) -> float:
    return STROKE_NUMBER - ((STROKE_NUMBER * num_in_percent) / 100)

@app.before_request
def startup_connection() -> None:
    switch.get_connection()

@app.route("/api/ports/<path:port_id>")
def get_info_port(port_id: str):
    return jsonify({port_id: switch.interfaces_dict.get(port_id)})

@app.route("/logs")
def logs() -> str:
    logs = switch.get_logs()
    return render_template(
        "logs.html",
        user=device["username"],
        logs=logs
        )

@app.route("/")
def index() -> str:
    version = switch.get_version()
    model_number = switch.get_model_number()
    cpu_usage = switch.get_cpu_utilization()
    memory_usage = switch.get_memory_utilization()
    device_uptime = switch.get_device_uptime()
    interfaces_count = len(switch.get_interfaces())
    interfaces = switch.get_interfaces()
    logs = switch.get_logs()
    return render_template(
        "index.html",
        version=version,
        model_number=model_number,
        ip_address=device["host"],
        user=device["username"],
        stroke_number=STROKE_NUMBER,
        cpu_usage=cpu_usage,
        cpu_stroke_offset=calculate_stroke_offset(cpu_usage),
        memory_usage=int(memory_usage),
        memory_stroke_offset=calculate_stroke_offset(memory_usage),
        device_uptime=device_uptime,
        interfaces_count=interfaces_count,
        interfaces=interfaces,
        logs=logs
    )


def main() -> None:
    app.run(debug=True)


if __name__ == "__main__":
    main()
