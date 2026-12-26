#Class to assign token to PII
class TokenManager:

    #Initializer
    def __init__(self):
        self.token_store = {}
        self.counters = {}

    #Function that geerate token
    def get_token(self, entity_type, original_value):
        # Checking whether this PII already has a token
        for token, details in self.token_store.items():
            if (details["entity_type"] == entity_type and details["original_value"] == original_value):
                return token
        # Generates a new token
        self.counters[entity_type] = (self.counters.get(entity_type, 0) + 1)
        token = f"[{entity_type}_{self.counters[entity_type]}]"
        # Store original value and token mapping
        self.token_store[token] = {"entity_type": entity_type,"original_value": original_value}
        return token
