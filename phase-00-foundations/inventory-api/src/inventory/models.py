class Device:
    def __init__(self, hostname: str, ip_address: str, vendor: str, model: str, status: str = "active") -> None:
        self.hostname = hostname
        self.ip_address = ip_address
        self.vendor = vendor
        self.model = model
        self.status = status

    def activate(self) -> None:
        self.status = "active"

    def set_maintenance(self) -> None:
        self.status = "maintenance"

    def deactivate(self) -> None:
        self.status = "inactive"

    def summary(self) -> str:
        return f"[{self.status.upper()}] {self.hostname} ({self.ip_address}) - {self.vendor} {self.model}"
    
    def __str__(self) -> str:
        return self.summary()

    def __repr__(self) -> str:
        return f"Device(hostname={self.hostname!r}, ip_address={self.ip_address!r}, vendor={self.vendor!r}, model={self.model!r}, status={self.status!r})"