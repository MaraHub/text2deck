import os
import json
import yaml
import hashlib
import sys

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from layouts.process_steps import render_process_steps
from layouts.framework_list import render_framework_list


from config import *
from layouts.concept_boxes import render_concept_boxes

SCOPES = [
    "https://www.googleapis.com/auth/presentations",
    "https://www.googleapis.com/auth/drive.file"
]

STATE_FILE = "deployment_state.yaml"
DECK_FILE = "deck.yaml"


# ---------------------------------------------------
# AUTH
# ---------------------------------------------------
def get_service():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json", SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("slides", "v1", credentials=creds)


# ---------------------------------------------------
# HASHING
# ---------------------------------------------------
def slide_hash(slide):

    payload = {
        "slide": slide,
        "config": {
            "TITLE_FONT_SIZE": TITLE_FONT_SIZE,
            "SUBTITLE_FONT_SIZE": SUBTITLE_FONT_SIZE,
            "BOX_TITLE_FONT_SIZE": BOX_TITLE_FONT_SIZE,
            "BOX_BODY_FONT_SIZE": BOX_BODY_FONT_SIZE,
            "BOX_HEIGHT": BOX_HEIGHT,
            "CONTENT_START_Y": CONTENT_START_Y
        }
    }

    return hashlib.md5(
        json.dumps(payload, sort_keys=True).encode()
    ).hexdigest()


# ---------------------------------------------------
# STATE
# ---------------------------------------------------
def load_state():
    if not os.path.exists(STATE_FILE):
        return {}
    with open(STATE_FILE) as f:
        return yaml.safe_load(f) or {}


def save_state(state):
    with open(STATE_FILE, "w") as f:
        yaml.dump(state, f)


# ---------------------------------------------------
# CREATE SLIDE
# ---------------------------------------------------
def create_slide(service, presentation_id, slide):

    slide_id = slide["id"]

    # ---------------------------------------------------
    # SAFE DELETE (only if slide exists)
    # ---------------------------------------------------
    try:
        service.presentations().batchUpdate(
            presentationId=presentation_id,
            body={
                "requests": [{
                    "deleteObject": {
                        "objectId": slide_id
                    }
                }]
            }
        ).execute()
    except:
        pass  # slide might not exist yet

    # ---------------------------------------------------
    # CREATE BLANK SLIDE
    # ---------------------------------------------------
    service.presentations().batchUpdate(
        presentationId=presentation_id,
        body={
            "requests": [{
                "createSlide": {
                    "objectId": slide_id,
                    "slideLayoutReference": {
                        "predefinedLayout": "BLANK"
                    }
                }
            }]
        }
    ).execute()

    requests = []

    # ---------------- TITLE ----------------
    title_id = f"{slide_id}_title"

    requests.append({
        "createShape": {
            "objectId": title_id,
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": slide_id,
                "size": {
                    "height": {"magnitude": 60, "unit": "PT"},
                    "width": {"magnitude": USABLE_WIDTH, "unit": "PT"}
                },
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": CONTENT_START_X,
                    "translateY": TITLE_Y,
                    "unit": "PT"
                }
            }
        }
    })

    requests.append({
        "insertText": {
            "objectId": title_id,
            "text": slide["title"]
        }
    })

    requests.append({
        "updateTextStyle": {
            "objectId": title_id,
            "style": {
                "fontSize": {"magnitude": TITLE_FONT_SIZE, "unit": "PT"},
                "bold": True
            },
            "fields": "fontSize,bold"
        }
    })

    requests.append({
        "updateParagraphStyle": {
            "objectId": title_id,
            "style": {"alignment": "START"},
            "fields": "alignment"
        }
    })

    # ---------------- SUBTITLE ----------------
    subtitle = slide.get("subtitle")

    if subtitle:
        subtitle_id = f"{slide_id}_subtitle"

        requests.append({
            "createShape": {
                "objectId": subtitle_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": 30, "unit": "PT"},
                        "width": {"magnitude": USABLE_WIDTH, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": CONTENT_START_X,
                        "translateY": SUBTITLE_Y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "insertText": {
                "objectId": subtitle_id,
                "text": subtitle
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": subtitle_id,
                "style": {
                    "fontSize": {"magnitude": SUBTITLE_FONT_SIZE, "unit": "PT"}
                },
                "fields": "fontSize"
            }
        })

        requests.append({
            "updateParagraphStyle": {
                "objectId": subtitle_id,
                "style": {"alignment": "START"},
                "fields": "alignment"
            }
        })

    # ---------------- LAYOUT SWITCH ----------------
    layout_type = slide.get("layout")

    if layout_type == "concept_boxes":
        render_concept_boxes(requests, slide_id, slide)

    elif layout_type == "process_steps":
        render_process_steps(requests, slide_id, slide)

    elif layout_type == "framework_list":
        render_framework_list(requests, slide_id, slide)

    # ---------------- EXECUTE ----------------
    service.presentations().batchUpdate(
        presentationId=presentation_id,
        body={"requests": requests}
    ).execute()


# ---------------------------------------------------
# MAIN
# ---------------------------------------------------
def main():

    force_refresh = "--refresh" in sys.argv

    service = get_service()

    with open(DECK_FILE) as f:
        deck = yaml.safe_load(f)

    slides = deck["deck"]["slides"]

    state = load_state()

    if "presentation_id" not in state:
        presentation = service.presentations().create(
            body={"title": deck["deck"]["title"]}
        ).execute()

        state["presentation_id"] = presentation["presentationId"]
        state["slides"] = {}

        print("Created new presentation:")
        print(f"https://docs.google.com/presentation/d/{state['presentation_id']}/edit")
    else:
        print("Using existing presentation:")
        print(f"https://docs.google.com/presentation/d/{state['presentation_id']}/edit")

    presentation_id = state["presentation_id"]

    for slide in slides:

        slide_id = slide["id"]
        current_hash = slide_hash(slide)

        if force_refresh or slide_id not in state["slides"]:
            print(f"Refreshing slide: {slide_id}")
            create_slide(service, presentation_id, slide)
            state["slides"][slide_id] = current_hash

        elif state["slides"][slide_id] != current_hash:
            print(f"Updating slide: {slide_id}")
            create_slide(service, presentation_id, slide)
            state["slides"][slide_id] = current_hash

    save_state(state)


if __name__ == "__main__":
    main()