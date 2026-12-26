from PII_Database.PII_DB_Connection import get_mappings

#function to restore the PII back to document
def restore_document(masked_document, session_id):
    # Retrieve token mappings from SQLite
    mappings = get_mappings(session_id)
    restored_document = masked_document
    # Replace tokens with original PII values
    for token, details in mappings.items():
        original_value = details["original_value"]
        restored_document = restored_document.replace(token,original_value)
    return restored_document
