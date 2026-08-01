from fireblocks.client import Fireblocks
from fireblocks.client_configuration import ClientConfiguration
from fireblocks.base_path import BasePath

from app.config import (
    FIREBLOCKS_API_KEY,
    FIREBLOCKS_SECRET_KEY_PATH,
    FIREBLOCKS_ENV,
)


def get_fireblocks_client():

    with open(FIREBLOCKS_SECRET_KEY_PATH, "r") as f:
        secret_key = f.read()

    base_path = (
        BasePath.Sandbox
        if FIREBLOCKS_ENV.lower() == "sandbox"
        else BasePath.US
    )

    configuration = ClientConfiguration(
        api_key=FIREBLOCKS_API_KEY,
        secret_key=secret_key,
        base_path=base_path,
    )

    return Fireblocks(configuration)