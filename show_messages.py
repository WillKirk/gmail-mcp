from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

# 1. Load the saved credentials from token file
creds = Credentials.from_authorized_user_file("tokens/personal.json", SCOPES)

# 2. Build Gmail API client using above credentials
service = build("gmail", "v1", credentials=creds)

# 3. Search for matching messages (IDs only)
response = service.users().messages().list(userId="me", maxResults=5, q="category:promotions").execute()
messages = response.get("messages", [])

# 4. For each ID, fetch just the headers I care about

def get_https_unsubscribe(value):
    if not value:
        return None
    values = value.split(",")
    for v in values:
        v = v.strip("<> ")
        if v.startswith("https://"):
            return v
    return None

for message in messages:
    headers = {}
    detail = service.users().messages().get(
        userId="me",
        id=message["id"],
        format="metadata",
        metadataHeaders=["From", "Subject", "List-Unsubscribe", "List-Unsubscribe-Post"]
    ).execute()
    for item in detail["payload"]["headers"]:
        headers[item["name"]] = item["value"]
    print(headers.get("From"))
    print(headers.get("Subject"))
    print(headers.get("List-Unsubscribe-Post"))
    # print(headers.get("List-Unsubscribe"))
    print(get_https_unsubscribe(headers.get("List-Unsubscribe")))

    print()


