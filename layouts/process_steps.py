from config import *

def render_process_steps(requests, slide_id, slide):

    steps = slide.get("steps", [])
    n = len(steps)

    if n == 0:
        return

    gap = 40
    MAX_BOX_WIDTH = 200

    total_gap = gap * (n - 1)
    calculated_width = (USABLE_WIDTH - total_gap) / n
    box_width = min(MAX_BOX_WIDTH, calculated_width)

    total_width = (box_width * n) + total_gap
    start_x = CONTENT_START_X + (USABLE_WIDTH - total_width) / 2
    base_y = CONTENT_START_Y

    HEADER_HEIGHT = 44
    HEADER_BODY_GAP = 12
    BODY_HEIGHT = BOX_HEIGHT - HEADER_HEIGHT - HEADER_BODY_GAP

    for i, step in enumerate(steps):

        x = start_x + i * (box_width + gap)
        y = base_y

        header_id = f"{slide_id}_step_{i}_header"
        body_id = f"{slide_id}_step_{i}_body"
        number_id = f"{slide_id}_step_{i}_number"
        title_id = f"{slide_id}_step_{i}_title"

        # ---------------- HEADER ----------------
        requests.append({
            "createShape": {
                "objectId": header_id,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": HEADER_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": box_width, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": x,
                        "translateY": y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "updateShapeProperties": {
                "objectId": header_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {
                            "color": {"rgbColor": PROCESS_HEADER_COLOR}
                        }
                    }
                },
                "fields": "shapeBackgroundFill"
            }
        })

        # ---------------- NUMBER ----------------
        requests.append({
            "createShape": {
                "objectId": number_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": HEADER_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": 50, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": x + 10,
                        "translateY": y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "insertText": {
                "objectId": number_id,
                "text": f"{i+1:02d}"
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": number_id,
                "style": {
                    "fontSize": {
                        "magnitude": PROCESS_NUMBER_FONT_SIZE,
                        "unit": "PT"
                    },
                    "bold": True
                },
                "fields": "fontSize,bold"
            }
        })

        requests.append({
            "updateParagraphStyle": {
                "objectId": number_id,
                "style": {"alignment": "START"},
                "fields": "alignment"
            }
        })

        # ---------------- TITLE ----------------
        requests.append({
            "createShape": {
                "objectId": title_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": HEADER_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": box_width - 65, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": x + 65,
                        "translateY": y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "insertText": {
                "objectId": title_id,
                "text": step.get("title", "")
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": title_id,
                "style": {
                    "fontSize": {
                        "magnitude": PROCESS_TITLE_FONT_SIZE,
                        "unit": "PT"
                    },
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

        # ---------------- BODY BOX ----------------
        body_y = y + HEADER_HEIGHT + HEADER_BODY_GAP

        requests.append({
            "createShape": {
                "objectId": body_id,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": BODY_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": box_width, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": x,
                        "translateY": body_y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "updateShapeProperties": {
                "objectId": body_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {
                            "color": {"rgbColor": PROCESS_BODY_COLOR}
                        }
                    },
                    "contentAlignment": "TOP"
                },
                "fields": "shapeBackgroundFill,contentAlignment"
            }
        })

        body_text = ""
        for line in step.get("text", []):
            body_text += line + "\n"

        requests.append({
            "insertText": {
                "objectId": body_id,
                "text": body_text.strip()
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": body_id,
                "style": {
                    "fontSize": {
                        "magnitude": BOX_BODY_FONT_SIZE,
                        "unit": "PT"
                    }
                },
                "fields": "fontSize"
            }
        })

        requests.append({
            "updateParagraphStyle": {
                "objectId": body_id,
                "style": {"alignment": "START"},
                "fields": "alignment"
            }
        })