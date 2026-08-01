# Fireblocks API

This project exposes a FastAPI service for interacting with the Fireblocks API. It provides endpoints for listing supported assets, reading vault information, and creating transactions.

## 1. Initialize the project

Clone the repository and install the dependencies:

```bash
cd fireblocks_api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Set environment variables

Create a `.env` file in the project root with the following values:

```env
FIREBLOCKS_API_KEY=your_fireblocks_api_key
FIREBLOCKS_SECRET_KEY_PATH=fireblocks_secret.key
FIREBLOCKS_ENV=mainnet
SWAGGER_USERNAME=admin
SWAGGER_PASSWORD=your_secure_password
```

### Notes
- `FIREBLOCKS_API_KEY` is your Fireblocks API key.
- `FIREBLOCKS_SECRET_KEY_PATH` should point to a file containing your Fireblocks secret key.
- `FIREBLOCKS_ENV` can be set to `mainnet` or another supported environment value.
- `SWAGGER_USERNAME` and `SWAGGER_PASSWORD` are used to protect the Swagger documentation.


## 3. Start the project

Run the API locally:

```bash
uvicorn app.main:app --reload
```

Once started, you can open:
- http://localhost:8000/ for the health check
- http://localhost:8000/docs for the Swagger UI

## API reference

### Health
- `GET /`
- Returns a simple health status payload.

### Assets
- `GET /assets/get-all-assets`
  - Returns all supported assets from Fireblocks.
- `GET /assets/get-assets-by-network?network=ETH`
  - Returns assets filtered by a specific network such as `ETH`, `BTC`, or `XRP`.

### Vaults
- `GET /vaults/get-vault-assets?vault_id={vault_id}&asset_id={asset_id}`
  - Retrieves asset details for a specific vault account and asset.
- `GET /vaults/get-vault?vault_id={vault_id}`
  - Retrieves a vault account by its ID.
- `GET /vaults/get-vault-asset-address?vault_id={vault_id}&asset_id={asset_id}`
  - Retrieves wallet addresses associated with a vault account asset.

### Transactions
- `GET /transactions/get-transaction?txn_id={txn_id}`
  - Fetches details for a specific transaction by ID.
- `POST /transactions/vault-transfer`
  - Creates a transfer between two vault accounts.
- `POST /transactions/transfer-to-external`
  - Creates a transfer from a vault account to an external address.

## Request examples

### Vault transfer

```json
{
  "source_vault_id": "vault-id-1",
  "destination_vault_id": "vault-id-2",
  "asset_id": "USDC",
  "amount": "0.01",
  "external_id": "transfer-001"
}
```

### Transfer to external address

```json
{
  "source_vault_id": "vault-id-1",
  "destination_address": "0x1234567890abcdef1234567890abcdef12345678",
  "asset_id": "USDC",
  "amount": "0.01",
  "external_id": "external-transfer-001"
}
```
