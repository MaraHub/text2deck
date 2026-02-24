from config import *

def render_framework_list(requests, slide_id, slide):

    items = slide.get("items", [])
    n = len(items)

    if n == 0:
        return

    # ---- Layout Constants (tight list layout) ----
    ROW_HEIGHT = 42
    ROW_GAP = 14
    ICON_SIZE = 32
    LABEL_HEIGHT = 20
    LABEL_WIDTH = 120

    start_x = CONTENT_START_X + 40
    start_y = CONTENT_START_Y

    for i, item in enumerate(items):

        y = start_y + i * (ROW_HEIGHT + ROW_GAP)

        strip_id = f"{slide_id}_strip_{i}"
        icon_id = f"{slide_id}_icon_{i}"
        label_id = f"{slide_id}_label_{i}"
        text_id = f"{slide_id}_text_{i}"

        # ---------------- GRAY STRIP (borderless) ----------------
        requests.append({
            "createShape": {
                "objectId": strip_id,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": ROW_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": USABLE_WIDTH - 80, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": start_x,
                        "translateY": y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "updateShapeProperties": {
                "objectId": strip_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {
                            "color": {"rgbColor": FRAMEWORK_ROW_BG_COLOR}
                        }
                    },
                    "outline": {
                        "outlineFill": {
                            "solidFill": {
                                "color": {"rgbColor": FRAMEWORK_ROW_BG_COLOR}
                            }
                        }
                    }
                },
                "fields": "shapeBackgroundFill,outline"
            }
        })

        # ---------------- ICON (overlapping strip) ----------------
        icon_url = item.get("icon_url")

        if icon_url:
            requests.append({
                "createImage": {
                    "objectId": icon_id,
                    "url": icon_url,
                    "elementProperties": {
                        "pageObjectId": slide_id,
                        "size": {
                            "height": {"magnitude": ICON_SIZE, "unit": "PT"},
                            "width": {"magnitude": ICON_SIZE, "unit": "PT"}
                        },
                        "transform": {
                            "scaleX": 1,
                            "scaleY": 1,
                            "translateX": start_x - ICON_SIZE/2,
                            "translateY": y + (ROW_HEIGHT - ICON_SIZE)/2,
                            "unit": "PT"
                        }
                    }
                }
            })

        # ---------------- TITLE PILL ----------------
        requests.append({
            "createShape": {
                "objectId": label_id,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": LABEL_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": LABEL_WIDTH, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": start_x + 20,
                        "translateY": y + (ROW_HEIGHT - LABEL_HEIGHT)/2,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "updateShapeProperties": {
                "objectId": label_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {
                            "color": {"rgbColor": item.get("color")}
                        }
                    },
                    "outline": {
                        "outlineFill": {
                            "solidFill": {
                                "color": {"rgbColor": item.get("color")}
                            }
                        }
                    }
                },
                "fields": "shapeBackgroundFill,outline"
            }
        })

        requests.append({
            "insertText": {
                "objectId": label_id,
                "text": item.get("title", "").upper()
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": label_id,
                "style": {
                    "fontSize": {"magnitude": 9, "unit": "PT"},
                    "bold": True,
                    "foregroundColor": {
                        "opaqueColor": {
                            "rgbColor": {"red":1,"green":1,"blue":1}
                        }
                    }
                },
                "fields": "fontSize,bold,foregroundColor"
            }
        })

        requests.append({
            "updateParagraphStyle": {
                "objectId": label_id,
                "style": {"alignment": "CENTER"},
                "fields": "alignment"
            }
        })

        # ---------------- INLINE BULLET TEXT ----------------
        body_text = ""
        for line in item.get("text", []):
            body_text += "• " + line + "  "

        requests.append({
            "createShape": {
                "objectId": text_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "height": {"magnitude": ROW_HEIGHT, "unit": "PT"},
                        "width": {"magnitude": USABLE_WIDTH - 300, "unit": "PT"}
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": start_x + LABEL_WIDTH + 40,
                        "translateY": y,
                        "unit": "PT"
                    }
                }
            }
        })

        requests.append({
            "insertText": {
                "objectId": text_id,
                "text": body_text.strip()
            }
        })

        requests.append({
            "updateTextStyle": {
                "objectId": text_id,
                "style": {
                    "fontSize": {"magnitude": 9, "unit": "PT"}
                },
                "fields": "fontSize"
            }
        })

        requests.append({
            "updateParagraphStyle": {
                "objectId": text_id,
                "style": {"alignment": "START"},
                "fields": "alignment"
            }
        })