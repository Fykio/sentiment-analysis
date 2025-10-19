# Sentiment Analysis with Azure AI Language

This project demonstrates how to perform sentiment analysis on text using Azure AI Language service. It includes a Python script to analyze sentiment and a `requirements.txt` file to manage dependencies.

## Project Structure

```
.
├── .env.example
├── README.md
├── requirements.txt
└── sentiment.py
```

## Setup

### Prerequisites

*   Python 3.7 or higher
*   An active Azure subscription
*   An Azure AI Language resource

### 1. Create an Azure AI Language Resource

If you don't have one already, create an Azure AI Language resource in the Azure portal. Make sure to note down your **endpoint** and **key**, as you will need them to run the application.

### 2. Clone the Repository

```bash
git clone https://github.com/fykio/azure-ai-sentiment-analysis.git
cd azure-ai-sentiment-analysis
```

### 3. Run the application

```bash
# setup and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# install dependencies
pip install -r requirements.txt

# run the app
python3 sentiment.py
```

The script will analyze a predefined text and print the sentiment (positive, neutral, or negative) along with confidence scores. This script uses the `azure-ai-textanalytics` library to interact with the Azure AI Language service.
    