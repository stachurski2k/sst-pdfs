import requests
import json

API_URL = "http://127.0.0.1:8000/generate-pdf"

def generate_pdf(title: str, name: str, data: list[str], include_image: bool, output_filename: str = "generated_report.pdf"):
    payload = {
        "title": title,
        "name": name,
        "data": data,
        "include_image": include_image
    }

    headers = {
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(API_URL, headers=headers, data=json.dumps(payload))
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx or 5xx)

        if response.headers.get("Content-Type") == "application/pdf":
            with open(output_filename, "wb") as f:
                f.write(response.content)
            print(f"PDF generated successfully: {output_filename}")
        else:
            print(f"Unexpected response content type: {response.headers.get('Content-Type')}")
            print(f"Response content: {response.text}")

    except requests.exceptions.ConnectionError as e:
        print(f"Error: Could not connect to the API at {API_URL}. Is the FastAPI server running?")
        print(e)
    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the request: {e}")
        if response is not None:
            print(f"Response status code: {response.status_code}")
            print(f"Response content: {response.text}")

if __name__ == "__main__":
    print("\n--- Generating PDF with image ---")
    generate_pdf(
        title="Client Test Report with Image",
        name="Alice Smith",
        data=["Client Data 1", "Client Data 2", "Client Data 3"],
        include_image=True,
        output_filename="client_report_with_image.pdf"
    )

    print("\n--- Generating PDF without image ---")
    generate_pdf(
        title="Client Test Report without Image",
        name="Bob Johnson",
        data=["Another Data Point", "Yet Another"],
        include_image=False,
        output_filename="client_report_no_image.pdf"
    )
