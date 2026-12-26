# PrivShield AI – AI-Powered Privacy & Compliance Application

## Overview

**PrivShield AI** is an AI-powered privacy and compliance application designed to identify and protect Personally Identifiable Information (PII) within documents.

The application focuses on reducing sensitive data exposure through configurable PII detection, consistent tokenization, and automated masking.

The goal is to provide a privacy-aware processing layer that can be integrated into enterprise AI and document-processing workflows.

## Problem Statement

Enterprise organizations process documents containing sensitive information such as:

- Personal names
- Email addresses
- Phone numbers
- Dates of birth
- Addresses
- Identification numbers
- Bank and account information
- Employee and organizational information

Exposing this information to external systems or AI applications can introduce privacy and data protection risks.

PrivShield AI addresses this challenge by detecting sensitive information and replacing it with consistent tokens before further processing.

## Service 1 – PII Detection & Masking

The first service focuses on identifying and masking sensitive information.

### Key Features

- **PII Detection:** Identifies sensitive entities using Microsoft Presidio and custom regular-expression patterns.
- **Custom Recognizers:** Supports configurable patterns for enterprise-specific information.
- **Entity Classification:** Categorizes detected information according to entity types.
- **Consistent Tokenization:** Replaces original values with entity-specific tokens.
- **Duplicate Handling:** Reuses existing tokens when the same sensitive value appears multiple times.
- **PII Masking:** Replaces sensitive values while preserving document readability.
- **Token Mapping:** Maintains the relationship between original values and generated tokens.
- **Restoration Support:** Supports authorized restoration using stored token mappings.
- **Interactive Interface:** Provides a Streamlit-based interface for document processing and visualization.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Microsoft Presidio | PII detection framework |
| Regular Expressions | Custom pattern-based detection |
| SQLite | Persistent token mapping storage |
| Streamlit | Interactive user interface |

## Application Workflow

1. User provides document content through the Streamlit interface.
2. The PII Analyzer processes the input.
3. Configured recognizers identify sensitive information.
4. Detected entities are classified and processed.
5. The Token Manager generates or retrieves corresponding tokens.
6. Token mappings are maintained in SQLite.
7. The masking module replaces original sensitive values.
8. The application displays the protected document.

## Architecture

```text
                 User
                  |
                  v
            Streamlit UI
                  |
                  v
             PII Analyzer
                  |
          Presidio + Regex
                  |
                  v
           Entity Processing
                  |
                  v
             Token Manager
                  |
                  v
            SQLite Database
             (Token Mapping)
                  |
                  v
             PII Masking
                  |
                  v
          Protected Document
```

## Example

### Original Document

Jane Smith has an email address jane.smith@example.com and phone number +91 9876543210.

### Masked Document

[CLIENT_1] has an email address [EMAIL_1] and phone number [PHONE_1].

The generated tokens maintain consistent references to the corresponding original values.

## Project Structure

```text
PrivShield_AI/
│
├── app.py
│
├── PII_Detecting_Masking/
│   └── PII_Analyser.py
│
├── storage/
│   └── mapping_store.py
│
├── core/
│   ├── token_manager.py
│   └── restorer.py
│
├── requirements.txt
├── mappings.db
└── README.md
```

*Note: Update the folder structure above to match your actual repository before publishing.*

## Installation & Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd PrivShield_AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## Security Considerations

- Original PII values should be protected through appropriate database security controls.
- Token mappings should only be accessible to authorized users.
- Sensitive mapping data should be encrypted at rest in production deployments.
- Document-specific access controls and retention policies should be implemented.
- Demonstration data should be synthetic rather than real personal information.

## Future Enhancements

- Additional PII entity recognizers.
- NLP-based entity detection.
- Advanced document-format support.
- Enhanced database security and access management.
- Integration with locally hosted LLMs using Ollama.
- Additional AI-powered compliance review services.

## Project Status

**Current Development Stage:** Service 1 – PII Detection & Masking completed.

Additional services are planned as part of the PrivShield AI application roadmap.

## Disclaimer

PrivShield AI is a development project demonstrating PII detection, tokenization, and masking capabilities. It is not independently certified for regulatory compliance or intended to replace enterprise security controls.

## Author

**Monica Raja**

GitHub: <YOUR_GITHUB_PROFILE_URL>
