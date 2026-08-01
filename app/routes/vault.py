from fastapi import APIRouter, HTTPException, Query

from app.fireblocks_client import get_fireblocks_client
from app.schemas import GetVaultAssetsRequest
from app.schemas import ApiResponse
import json

router = APIRouter(prefix="/vaults", tags=["Vaults"])


@router.get("/get-vault-assets")
def get_vault_assets(
    vault_id: str = Query(..., description="Vault Account ID"),
    asset_id: str = Query(..., description="Asset ID")):

    fb = get_fireblocks_client()

    try:
        with fb:
            vault_asset = fb.vaults.get_vault_account_asset(
                vault_account_id=vault_id,
                asset_id=asset_id
            )

            response = vault_asset.result()

            return ApiResponse(
                success=True,
                data=json.loads(response.data.to_json()),
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/get-vault")
def get_vault(vault_id: str = Query(..., description="Vault Account ID")):

    fb = get_fireblocks_client()

    try:
        with fb:
            vault_asset = fb.vaults.get_vault_account(
                vault_account_id=vault_id,
            )

            response = vault_asset.result()

            return ApiResponse(
                success=True,
                data=json.loads(response.data.to_json()),
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/get-vault-asset-address")
def get_vault_asset_address(vault_id: str = Query(..., description="Vault Account ID"), asset_id: str = Query(..., description="Asset ID")):

    fb = get_fireblocks_client()

    try:
        with fb:
            vault_asset = fb.vaults.get_vault_account_asset_addresses_paginated(
                vault_account_id=vault_id,
                asset_id=asset_id
            )

            response = vault_asset.result()

            return ApiResponse(
                success=True,
                data=json.loads(response.data.to_json()),
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))