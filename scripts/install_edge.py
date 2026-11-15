"""Descarga Edge oficial para Linux x64 y verifica su SHA256 antes de extraerlo."""

import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import urllib.request


VERSION = "155.0.4283.62-1"
SHA256 = "3e53834d9d6e505bc57e6bff44d92cfe8cf0bed9064e88efc5b0d8f1c75f70fa"
URL = ("https://packages.microsoft.com/repos/edge/pool/main/m/microsoft-edge-stable/"
       f"microsoft-edge-stable_{VERSION}_amd64.deb")


def main():
    destination = Path(os.getenv("QA_EDGE_PATH", ".tools/edge")).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temporary:
        archive = Path(temporary) / "edge.deb"
        digest = hashlib.sha256()
        with urllib.request.urlopen(URL, timeout=120) as response, archive.open("wb") as output:
            while chunk := response.read(1024 * 1024):
                digest.update(chunk)
                output.write(chunk)
        if digest.hexdigest() != SHA256:
            raise RuntimeError("El SHA256 de Edge no coincide con el paquete oficial esperado")
        subprocess.run(["dpkg-deb", "-x", str(archive), str(destination)], check=True)
    print(f"Edge verificado: {destination / 'opt/microsoft/msedge/msedge'}")


if __name__ == "__main__":
    main()
