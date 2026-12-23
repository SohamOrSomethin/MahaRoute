Setup notes
Soham's laptop
OS: Windows 11 Home Single Language
CPU: AMD Ryzen 5 4600H
RAM: 8 GB
GPU: NVIDIA GTX 1650 Ti (not needed for this project)

Steps
Install Docker Desktop, Git, GitHub CLI and uv with winget.
Clone the repo and run uv sync.
Run docker run hello-world to check Docker.

Serving on 8 GB
Checked on: 2026-12-24
Image: ghcr.io/project-osrm/osrm-backend@sha256:e1929ae2818226284d7ef007329098a30851c11528ab3712bc9c8d68da78278b (v26.11.0)
Container memory: ~2.97 GiB serving (3.03 GiB peak during load) out of Docker Desktop's 3.509 GiB WSL2 limit (~85%).
Startup time: ~2 min 36 s to load data/osrm/base; all three route checks in docs/osrm_checks.md matched to the second.

