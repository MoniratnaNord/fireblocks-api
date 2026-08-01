from pydantic import BaseModel
from typing import Any


class CreateVaultRequest(BaseModel):
    name: str
    hidden_on_ui: bool = False
    auto_fuel: bool = False

class GetVaultAssetsRequest(BaseModel):
    vault_id: str
    asset_id: str

class ApiResponse(BaseModel):
    success: bool
    data: Any

class VaultTransferRequest(BaseModel):
    source_vault_id: str
    destination_vault_id: str
    asset_id: str
    amount: str
    external_id: str = None

class TransferToExternalRequest(BaseModel):
    source_vault_id: str
    destination_address: str
    asset_id: str
    amount: str
    external_id: str = None