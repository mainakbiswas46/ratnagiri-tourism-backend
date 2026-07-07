import os

from google.oauth2 import service_account
from googleapiclient.discovery import build


SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


def get_drive_service():
    credentials_path = os.getenv(
    "GOOGLE_APPLICATION_CREDENTIALS",
    "/etc/secrets/service-account.json"
    )

    if not os.path.exists(credentials_path):
        credentials_path = "service-account.json"

    credentials = service_account.Credentials.from_service_account_file(
        credentials_path,
        scopes=SCOPES
    )

    service = build(
        "drive",
        "v3",
        credentials=credentials
    )

    return service

def find_folder_by_name(folder_name):
    service = get_drive_service()

    results = service.files().list(
        q="mimeType='application/vnd.google-apps.folder'",
        fields="files(id,name)"
    ).execute()

    target = folder_name.strip().lower()

    for folder in results.get("files", []):
        current = folder["name"].strip().lower()

        if current == target:
            return folder["id"]

    return None

def get_images_from_folder(folder_id):
    service = get_drive_service()

    results = service.files().list(
        q=(
            f"'{folder_id}' in parents "
            "and mimeType contains 'image/'"
        ),
        fields="files(id,name)"
    ).execute()

    images = []

    for file in results.get("files", []):
        images.append({
            "name": file["name"],
            "url": f"https://drive.google.com/uc?export=view&id={file['id']}"
        })

    return images