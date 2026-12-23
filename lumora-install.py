"""Install one published Lumora package on an OpenBH or OpenViX receiver."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, build_opener


RELEASE = "https://github.com/tud2007/Lumora/releases/latest/download/"
MANIFEST = "lumora-updates.json"
MAX_MANIFEST = 64 * 1024
MAX_IPK = 128 * 1024 * 1024
CHUNK = 64 * 1024
VERSION = re.compile(r"[0-9][A-Za-z0-9.+~_-]{0,127}")
SHA256 = re.compile(r"[0-9a-f]{64}")
PACKAGES = {
    "skin": ("enigma2-plugin-skins-lumorafhd", "LumoraFHD and Lumora Style"),
    "event": ("enigma2-plugin-extensions-lumoraevent", "LumoraEvent"),
}


class HTTPSRedirects(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, message, headers, new_url):
        if urlsplit(new_url).scheme != "https":
            raise ValueError("The release server redirected the download outside HTTPS.")
        return super().redirect_request(request, fp, code, message, headers, new_url)


def receiver_opkg():
    if not hasattr(os, "geteuid") or os.geteuid() != 0:
        raise RuntimeError("Run this installer as root on the receiver.")
    info = Path("/usr/lib/enigma.info")
    image = ""
    if info.is_file():
        for line in info.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition("=")
            if key.strip().lower() == "distro":
                image = value.strip().strip("'\"").lower()
                break
    if image not in {"openbh", "openvix"}:
        raise RuntimeError("This Lumora release supports OpenBH and OpenViX.")
    executable = shutil.which("opkg")
    if executable is None:
        raise RuntimeError("opkg was not found on the receiver.")
    return executable


def read_release(fetch, package):
    with fetch(MANIFEST) as source:
        payload = source.read(MAX_MANIFEST + 1)
    if len(payload) > MAX_MANIFEST:
        raise ValueError("The release manifest is too large.")
    manifest = json.loads(payload)
    if not isinstance(manifest, dict) or type(manifest.get("schema")) is not int or manifest["schema"] != 1:
        raise ValueError("Unsupported Lumora release manifest.")
    packages = manifest.get("packages")
    if not isinstance(packages, dict):
        raise ValueError("The Lumora release manifest has no package list.")
    entry = packages.get(package)
    if entry is None:
        raise ValueError(f"{package} is unavailable in the latest release.")
    if not isinstance(entry, dict):
        raise ValueError(f"Invalid release entry for {package}.")
    version, digest, size = (entry.get(field) for field in ("version", "sha256", "size"))
    if (not isinstance(version, str) or not VERSION.fullmatch(version)
            or not isinstance(digest, str) or not SHA256.fullmatch(digest)
            or type(size) is not int or not 0 < size <= MAX_IPK):
        raise ValueError(f"Invalid version, size or checksum for {package}.")
    return version, digest, size


def installed_version(opkg, package):
    output = subprocess.run([opkg, "list-installed", package], check=True, stdout=subprocess.PIPE,
                            text=True, errors="replace").stdout
    for line in output.splitlines():
        name, delimiter, version = line.partition(" - ")
        if delimiter and name == package:
            return version.partition(" - ")[0].strip()
    return None


def is_newer(opkg, available, installed):
    comparison = subprocess.run([opkg, "compare-versions", available, ">>", installed],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
    if comparison.returncode not in (0, 1) or comparison.stdout.strip():
        raise RuntimeError(comparison.stdout.strip() or "opkg could not compare the package versions.")
    return comparison.returncode == 0


def download(fetch, archive, expected_size, expected_hash):
    digest = hashlib.sha256()
    remaining = expected_size
    with fetch(archive.name) as source, archive.open("wb") as target:
        while remaining:
            chunk = source.read(min(remaining, CHUNK))
            if not chunk:
                break
            target.write(chunk)
            digest.update(chunk)
            remaining -= len(chunk)
        if remaining or source.read(1):
            raise ValueError(f"Download size does not match the manifest for {archive.name}.")
    if digest.hexdigest() != expected_hash:
        raise ValueError(f"SHA-256 verification failed for {archive.name}.")


def install(package, name, opkg, fetch):
    version, digest, size = read_release(fetch, package)
    installed = installed_version(opkg, package)
    if installed and not is_newer(opkg, version, installed):
        print(f"{name} {installed} is already installed. Latest release: {version}.")
        return False

    filename = f"{package}_{version}_all.ipk"
    print(f"Downloading {name} {version} from the latest Lumora release.", flush=True)
    with TemporaryDirectory(prefix="lumora-install-") as directory:
        archive = Path(directory) / filename
        download(fetch, archive, size, digest)
        # Recheck after the download in case the GUI updater installed a newer version.
        installed = installed_version(opkg, package)
        if installed and not is_newer(opkg, version, installed):
            print(f"{name} {installed} is already installed. Latest release: {version}.")
            return False
        print("Download verified. Installing with opkg.", flush=True)
        subprocess.run([opkg, "install", str(archive)], check=True)
    print(f"{name} {version} installed. Restart the Enigma2 GUI when ready.")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=PACKAGES)
    args = parser.parse_args()
    package, name = PACKAGES[args.target]

    def fetch(filename):
        try:
            return opener.open(RELEASE + filename, timeout=30)
        except HTTPError as error:
            if error.code == 404:
                raise RuntimeError(f"The latest Lumora release does not contain {filename}.") from error
            raise

    opener = build_opener(HTTPSRedirects())
    try:
        changed = install(package, name, receiver_opkg(), fetch)
    except (OSError, ValueError, RuntimeError, URLError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Lumora installation failed: {error}\n")
    if changed:
        if args.target == "skin":
            print("Select LumoraFHD in Enigma2's skin settings after the restart.")
        else:
            print("Open LumoraEvent from the plugin browser with LumoraFHD active.")


if __name__ == "__main__":
    main()
