
# Azure Confidential Ledger Demo

This demo showcases how to use Azure Confidential Ledger to store and retrieve tamper-proof audit records. The application simulates a healthcare scenario where patient record access events are logged immutably.

## Overview

Azure Confidential Ledger provides a tamper-proof, blockchain-backed service for storing sensitive data with cryptographic integrity guarantees. This demo includes:

- Infrastructure as Code (IaC) using Bicep templates
- A Python application that writes audit entries to the ledger
- A reader script to retrieve and verify stored entries

## Architecture

- **Infrastructure**: Bicep templates provision an Azure Confidential Ledger instance
- **Application**: Python scripts using Azure SDK for Confidential Ledger
- **Security**: Mutual TLS authentication with ledger certificates

## Prerequisites

- Azure CLI installed
- Azure Developer CLI (azd) installed
- Python 3.8+
- Azure subscription with permissions to create Confidential Ledger resources
- Azure AD authentication configured (DefaultAzureCredential)

## Setup and Deployment

1. **Authenticate with Azure**:
   ```bash
   az login --tenant <your-tenant-id>
   ```

2. **Provision Infrastructure**:
   ```bash
   azd provision
   ```
   This will deploy the Confidential Ledger instance using the Bicep templates in the `infra/` directory.

3. **Install Dependencies**:
   ```bash
   pip install azure-identity azure-confidentialledger azure-confidentialledger-certificate
   ```

## Running the Demo

1. **Write an Audit Entry**:
   ```bash
   python main.py
   ```
   This writes a sample patient record access event to the ledger.

2. **Write Down the Transaction Id from the previous step in read.py**
    ```python
   txn_id = "REPLACE_WITH_TRANSACTION_ID_FROM_WRITE_STEP"
   ```

3. **Read an Entry**:
   ```bash
   python read.py
   ```
   This retrieves and displays a previously written entry.

## Key Concepts Demonstrated

- **Ledger Certificate Retrieval**: Automatically fetching the ledger's TLS certificate for secure communication
- **Entry Creation**: Writing structured audit data with cryptographic integrity
- **Entry Retrieval**: Reading back entries with verification of authenticity
- **Data Structure**: Storing JSON data as immutable ledger entries

## Security Features

- **Tamper-Proof Storage**: Once written, entries cannot be modified or deleted
- **Cryptographic Verification**: Each entry includes transaction receipts for integrity verification
- **Mutual TLS**: Secure communication using ledger-specific certificates
- **Azure AD Integration**: Authentication using managed identities or service principals

## Files Structure

```
├── azure.yaml              # Azure Developer CLI configuration
├── main.ps1                # PowerShell deployment script
├── parameters.json         # Deployment parameters
├── README.md               # This file
├── app/
│   └── simple-app/
│       ├── main.py         # Write audit entries
│       └── read.py         # Read audit entries
└── infra/
    ├── ledger.bicep        # Ledger-specific resources
    └── main.bicep          # Main infrastructure template
```

## Cleanup

To remove all deployed resources:
```bash
azd down
```

## Additional Resources

- [Azure Confidential Ledger Documentation](https://learn.microsoft.com/en-us/azure/confidential-ledger/)
- [Azure Confidential Ledger Python SDK](https://learn.microsoft.com/en-us/python/api/overview/azure/confidentialledger-readme)
- [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

## Troubleshooting

- Ensure your Azure account has permissions to create Confidential Ledger resources
- Verify that the ledger certificate is properly retrieved and saved
- Check Azure Monitor for deployment and runtime issues
- Confirm network connectivity to the ledger endpoint