// infra/confidential-ledger.bicep
param location string = resourceGroup().location
param ledgerName string
param principalId string = deployer().objectId // The Azure AD object ID of the user/service principal that will administer the ledger
param principalTenantId string = deployer().tenantId // The Azure AD tenant ID of the principal

resource ledger 'Microsoft.ConfidentialLedger/ledgers@2022-05-13' = {
  name: ledgerName
  location: location
  properties: {
    aadBasedSecurityPrincipals: [
      {
        ledgerRoleName: 'Administrator'
        principalId: principalId
        tenantId: principalTenantId
      }
    ]
    certBasedSecurityPrincipals: []
    ledgerType: 'Public'
  }
}

output confidentialLedgerUri string = ledger.properties.ledgerUri
output confidentialLedgerName string = ledger.name
