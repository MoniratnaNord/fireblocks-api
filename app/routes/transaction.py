from fastapi import APIRouter, HTTPException, Query

from app.fireblocks_client import get_fireblocks_client
from fireblocks.models.transfer_peer_path_type import TransferPeerPathType
from fireblocks.models.transaction_request import TransactionRequest
from fireblocks.models.transaction_request_amount import TransactionRequestAmount
from fireblocks.models.source_transfer_peer_path import SourceTransferPeerPath
from fireblocks.models.destination_transfer_peer_path import DestinationTransferPeerPath
from app.schemas import TransferToExternalRequest, VaultTransferRequest
from app.schemas import ApiResponse
import json

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.get("/get-transaction")
def get_transaction(
    txn_id: str = Query(..., description="Transaction ID")):

    fb = get_fireblocks_client()

    try:
        with fb:
            vault_asset = fb.transactions.get_transaction(
                tx_id = txn_id
            )

            response = vault_asset.result()

            return ApiResponse(
                success=True,
                data=json.loads(response.data.to_json()),
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/vault-transfer")
def vault_transfer(request:VaultTransferRequest):

    fb = get_fireblocks_client()

    try:
        with fb:
            transaction_request = TransactionRequest(
                asset_id=request.asset_id,
                amount=TransactionRequestAmount(request.amount),
                source= SourceTransferPeerPath(
                    type=TransferPeerPathType.VAULT_ACCOUNT,
                    id=request.source_vault_id
                ),
                destination= DestinationTransferPeerPath(
                    type=TransferPeerPathType.VAULT_ACCOUNT,
                    id=request.destination_vault_id
                ),
                external_tx_id=request.external_id
            )
            vault_transfer = fb.transactions.create_transaction(
                transaction_request=transaction_request
            )

            response = vault_transfer.result()

            return ApiResponse(
                success=True,
                data=json.loads(response.data.to_json()),
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/transfer-to-external")
def transfer_to_external(request:TransferToExternalRequest):

    fb = get_fireblocks_client()

    try:
        with fb:
            transaction_request = TransactionRequest(
                asset_id=request.asset_id,
                amount=TransactionRequestAmount(request.amount),
                source= SourceTransferPeerPath(
                    type=TransferPeerPathType.VAULT_ACCOUNT,
                    id=request.source_vault_id
                ),
                destination= DestinationTransferPeerPath(
                    type=TransferPeerPathType.ONE_TIME_ADDRESS,
                    one_time_address={
                        "address": request.destination_address
                    }
                ),
                external_tx_id=request.external_id
            )
            transfer_to_external = fb.transactions.create_transaction(
                transaction_request=transaction_request
            )

            response = transfer_to_external.result()

            return ApiResponse(
                success=True,
                data=json.loads(response.data.to_json()),
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))