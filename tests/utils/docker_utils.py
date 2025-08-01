"""
This module is used to start the database container.
"""

import os
import time

import docker
from dotenv import load_dotenv

load_dotenv()


def is_container_running(container):
    """
    This function is used to check if the container is running.
    """
    container.reload()
    return container.status == "running"


def wait_for_stability(container, stable_timeout=3, interval=1):
    """
    This function is used to wait for the container to start.
    """
    start_time = time.time()
    stable_count = 0

    while time.time() - start_time < stable_timeout:
        if is_container_running(container):
            stable_count += 1
        else:
            stable_count = 0
        if stable_count >= stable_timeout / interval:
            return True
        time.sleep(interval)
    return False


def start_database_container():
    """
    This function is used to start the database container.
    """
    # client = docker.from_env()
    client = docker.DockerClient(base_url="unix://var/run/docker.sock")
    container_name = os.getenv("TEST_DB_CONTAINER_NAME")

    scripts_dir = os.path.join(os.path.dirname(__file__), "..", "scripts")

    try:
        existing_container = client.containers.get(container_name)
        print(f"Container {container_name} already exists. stopping and removing...")
        existing_container.stop()
        existing_container.remove()
        print(f"Container {container_name} stopped and removed.")
    except docker.errors.NotFound:
        print(f"Container {container_name} not found. Starting new container...")

    # Define container configuration
    container_config = {
        "image": "postgres:17.5-alpine3.22",
        "name": container_name,
        "environment": {
            "POSTGRES_USER": os.getenv("TEST_DB_USER"),
            "POSTGRES_DB": os.getenv("TEST_DB_NAME"),
            "POSTGRES_PASSWORD": os.getenv("TEST_DB_PASSWORD"),
        },
        "volumes": [f"{scripts_dir}:/docker-entrypoint-initdb.d"],
        "network_mode": "try-fastapi-tdd_dev-network",
    }

    container = client.containers.run(
        **container_config,
        ports={"5432/tcp": 5435},
        detach=True,
    )

    while not is_container_running(container):
        print(f"Container {container_name} is not running. Waiting...")
        time.sleep(3)

    if not wait_for_stability(container):
        raise RuntimeError(f"Container {container_name} failed to start")

    print(f"Container {container_name} started with ID: {container.id}")

    return container
