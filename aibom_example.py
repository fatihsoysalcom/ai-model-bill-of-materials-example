import json

class AIModel:
    def __init__(self, name, version, algorithm, training_data_source, dependencies):
        self.name = name
        self.version = version
        self.algorithm = algorithm
        self.training_data_source = training_data_source
        self.dependencies = dependencies # e.g., libraries, frameworks

    def to_aibom_json(self):
        # This method simulates generating an AIBOM for the AI model.
        # It includes details beyond a traditional SBOM.
        return json.dumps({
            "model_name": self.name,
            "model_version": self.version,
            "algorithm_used": self.algorithm,
            "training_data_origin": self.training_data_source,
            "software_dependencies": self.dependencies,
            "description": "AI Bill of Materials (AIBOM) for a machine learning model."
        }, indent=4)

# Example Usage:

# Define an AI model with its components
fraud_detection_model = AIModel(
    name="FraudDetectorAI",
    version="1.2.0",
    algorithm="XGBoost",
    training_data_source="/data/processed/transaction_logs_2023.csv",
    dependencies=[
        "scikit-learn==1.3.0",
        "xgboost==2.0.2",
        "pandas==2.1.0",
        "tensorflow==2.13.0" # Example of a framework dependency
    ]
)

# Generate and print the AIBOM for the model
aibom_output = fraud_detection_model.to_aibom_json()
print(aibom_output)

# In a real-world scenario, this AIBOM would be stored, versioned,
# and used for security analysis, compliance, and risk management.
