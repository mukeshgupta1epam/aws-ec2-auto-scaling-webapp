from flask import Flask, jsonify
import urllib.request
import json

app = Flask(__name__)

METADATA_URL = "http://169.254.169.254/latest"

def get_instance_metadata():
    try:
        # Get IMDSv2 token
        token_request = urllib.request.Request(
            f"{METADATA_URL}/api/token",
            method="PUT",
            headers={
                "X-aws-ec2-metadata-token-ttl-seconds": "21600"
            }
        )

        with urllib.request.urlopen(
            token_request, timeout=3
        ) as response:
            token = response.read().decode()

        # Get instance identity document
        metadata_request = urllib.request.Request(
            f"{METADATA_URL}/dynamic/instance-identity/document",
            headers={
                "X-aws-ec2-metadata-token": token
            }
        )

        with urllib.request.urlopen(
            metadata_request, timeout=3
        ) as response:
            metadata = json.loads(response.read().decode())

        return {
            "region": metadata["region"],
            "availabilityZone": metadata["availabilityZone"]
        }

    except Exception as e:
        return {"error": str(e)}


@app.route("/", methods=["GET"])
def home():
    metadata = get_instance_metadata()

    if "error" in metadata:
        return jsonify(metadata), 503

    return jsonify(metadata)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
