from config import *

def render_concept_boxes(requests, slide_id, slide):

    boxes = slide.get("boxes")

    if not boxes:
        raw = slide.get("raw_points", [])
        boxes = [{"title": "", "text": [r]} for r in raw]

    n = len(boxes)
    if n == 0:
        return

    # ---------------- CONSTANT TYPOGRAPHY ----------------
    title_font = BOX_TITLE_FONT_SIZE
    body_font = BOX_BODY_FONT_SIZE

    # ---------------- LAYOUT SETTINGS ----------------
    gap = 28
    MAX_BOX_WIDTH = 220

    total_gap = gap * (n - 1)
    calculated_width = (USABLE_WIDTH - total_gap) / n
    box_width = min(MAX_BOX_WIDTH, calculated_width)

    total_width = (box_width * n) + total_gap

    # Center group horizontally
    start_x = CONTENT_START_X + (USABLE_WIDTH - total_width) / 2
    base_y = CONTENT_START_Y

    TITLE_BOX_HEIGHT = 40
    CONTENT_BOX_HEIGHT = BOX_HEIGHT - 50
    INNER_GAP = 4

    # ---------------- PANEL (BACKGROUND AROUND BOXES) ----------------
    PANEL_PADDING_X = 12
    PANEL_PADDING_Y = 8

    panel_width = total_width + (PANEL_PADDING_X * 2)
    panel_height = BOX_HEIGHT + (PANEL_PADDING_Y * 2)

    panel_x = start_x - PANEL_PADDING_X
    panel_y = base_y - PANEL_PADDING_Y

    panel_id = f"{slide_id}_panel"

    requests.append({
        "createShape": {
            "objectId": panel_id,
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": slide_id,
                "size": {
                    "height": {"magnitude": panel_height, "unit": "PT"},
                    "width": {"magnitude": panel_width, "unit": "PT"}
                },
                "transform": {
                    "scaleX": 1,
                    "scaleY": 1,
                    "translateX": panel_x,
                    "translateY": panel_y,
                    "unit": "PT"
                }
            }
        }
    })

    requests.append({
        "updateShapeProperties": {
            "objectId": panel_id,
            "shapeProperties": {
                "shapeBackgroundFill": {
                    "solidFill": {
                        "color": {"rgbColor": BACKGROUND_COLOR}
                    }
                },
                "outline": {
                    "outlineFill": {
                        "solidFill": {"alpha": 0}
                    }
                }
            },
            "fields": "shapeBackgroundFill,outline"
        }
    })

    # ---------------- BOX LOOP ----------------
    for i, box in enumerate(boxes):

        base_x = start_x + i * (box_width + gap)

        # ----- TITLE BOX -----
        title_id = f"{slide_id}_box_{i}_title"

        requests.append({
            "createShape": {
                "objectId": title_id,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": TITLE_BOX_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": box_width, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": base_x,
                        "translateY": base_y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "insertText": {
                "objectId": title_id,
                "text": box.get("title", "")
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": title_id,
                "style": {
                    "fontSize": {
                        "magnitude": title_font,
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

        requests.append({
            "updateShapeProperties": {
                "objectId": title_id,
                "shapeProperties": {
                    "contentAlignment": "TOP"
                },
                "fields": "contentAlignment"
            }
        })

        # ----- CONTENT BOX -----
        content_id = f"{slide_id}_box_{i}_content"

        requests.append({
            "createShape": {
                "objectId": content_id,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": CONTENT_BOX_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": box_width, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": base_x,
                        "translateY": base_y + TITLE_BOX_HEIGHT + INNER_GAP,
                        "unit": "PT"
                    }
                }
            }
        })

        # No bullets, just paragraphs
        content_text = ""
        for line in box.get("text", []):
            content_text += line + "\n"

        requests.append({
            "insertText": {
                "objectId": content_id,
                "text": content_text.strip()
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": content_id,
                "style": {
                    "fontSize": {
                        "magnitude": body_font,
                        "unit": "PT"
                    }
                },
                "fields": "fontSize"
            }
        })

        requests.append({
            "updateParagraphStyle": {
                "objectId": content_id,
                "style": {
                    "alignment": "START",
                    "spaceBelow": {
                        "magnitude": BOX_PARAGRAPH_SPACING,
                        "unit": "PT"
                    }
                },
                "fields": "alignment,spaceBelow"
            }
        })

        requests.append({
            "updateShapeProperties": {
                "objectId": content_id,
                "shapeProperties": {
                    "contentAlignment": "TOP"
                },
                "fields": "contentAlignment"
            }
        })

    # ---------------- BOTTOM NOTE ----------------
    bottom_note = slide.get("bottom_note")

    if bottom_note:

        bottom_id = f"{slide_id}_bottom_note"
        bottom_y = panel_y + panel_height + BOTTOM_NOTE_Y_OFFSET

        requests.append({
            "createShape": {
                "objectId": bottom_id,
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
                        "translateY": bottom_y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "insertText": {
                "objectId": bottom_id,
                "text": bottom_note
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": bottom_id,
                "style": {
                    "fontSize": {
                        "magnitude": BOTTOM_NOTE_FONT_SIZE,
                        "unit": "PT"
                    }
                },
                "fields": "fontSize"
            }
        })

        requests.append({
            "updateParagraphStyle": {
                "objectId": bottom_id,
                "style": {"alignment": "START"},
                "fields": "alignment"
            }
        })