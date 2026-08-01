from fastapi import APIRouter, HTTPException, Query

from app.fireblocks_client import get_fireblocks_client
from app.schemas import ApiResponse
import json

router = APIRouter(prefix="/assets", tags=["List Assets"])


@router.get("/get-all-assets")
def get_vault_assets():

    fb = get_fireblocks_client()

    try:
        with fb:
            supported_assets = fb.blockchains_assets.get_supported_assets()

            response = supported_assets.result()

            return ApiResponse(
                success=True,
                data=[asset.to_dict() for asset in response.data],
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/get-assets-by-network", description="Get all assets for a specific network (e.g., ETH, BTC, XRP etc.)")
def get_assets_by_network(network: str = Query(..., description="Network code (e.g., ETH, BTC, XRP etc.)")):

    fb = get_fireblocks_client()

    try:
        with fb:
            supported_assets = fb.blockchains_assets.get_supported_assets()

            response = supported_assets.result()

            assets = [asset.to_dict() for asset in response.data]

            filtered_assets = [
                asset
                for asset in assets
                if asset.get("nativeAsset", "").lower() == network.lower()
            ]

            return ApiResponse(
                success=True,
                data=filtered_assets,
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))