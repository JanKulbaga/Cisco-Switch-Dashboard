const ports = document.querySelectorAll("[data-port]")
const refreshButton = document.querySelector("[data-refresh-button]")

let selectedPort = null

refreshButton.addEventListener("click", () => window.location.reload())

const fetchPortInfo = async (port) => {
    const response = await fetch(`http://127.0.0.1:5000/api/ports/${encodeURIComponent(port)}`)
    const data = await response.json()
    return data
}

const showInterfaceDetail = (data, selectedPort) => {
    const interfaceName = document.querySelector("[data-interface-name]")
    const port = document.querySelector("[data-port-detail]")
    const vlan = document.querySelector("[data-vlan]")
    const speed = document.querySelector("[data-speed]")
    const duplex = document.querySelector("[data-duplex]")

    interfaceName.textContent = data[selectedPort].interface
    port.textContent = `Port ${data[selectedPort].interface_id}`
    if (!isNaN(data[selectedPort].speed))
        speed.textContent = `${data[selectedPort].speed} Mbps`
    else
        speed.textContent = data[selectedPort].speed
    vlan.textContent = data[selectedPort].vlan_id
    duplex.textContent = data[selectedPort].duplex
}

const selectPort = async (portElement) => {
    ports.forEach(port => {
        port.classList.remove("animate-pulse", "pointer-events-none")
    })

    portElement.classList.add("animate-pulse", "pointer-events-none")
    selectedPort = portElement.dataset.port
    const data = await fetchPortInfo(selectedPort)
    showInterfaceDetail(data, selectedPort)
}

ports.forEach(port => {
    port.addEventListener("click", (e) => {
        ports.forEach(port => {
            port.classList.remove("animate-pulse")
            port.classList.remove("pointer-events-none")
        })

        e.target.classList.add("animate-pulse")
        e.target.classList.add("pointer-events-none")
        const port = e.target.dataset.port
        fetchPortInfo(port)
    })}
)

if (ports) {
    ports.forEach(port => {
        port.addEventListener("click", () => selectPort(port))
    })
}

if (ports.length > 0) {
    selectPort(ports[0])
}
