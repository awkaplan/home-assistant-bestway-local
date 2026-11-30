"""HA fixtures. Hardware tests use independent simulated protocol endpoints."""

import pytest
import pytest_socket


@pytest.fixture(autouse=True)
def custom_integrations(enable_custom_integrations):
    """Allow Home Assistant to load the local custom integration."""


@pytest.fixture(autouse=True)
def loopback_sockets(request):
    """Honour the enable_socket marker after the HA plugin has disabled sockets."""
    if request.node.get_closest_marker("enable_socket"):
        pytest_socket.enable_socket()
