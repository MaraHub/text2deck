# config.py

# ---- Slide Geometry ----
SLIDE_TOTAL_WIDTH = 720
LEFT_MARGIN = 60
RIGHT_MARGIN = 60

USABLE_WIDTH = SLIDE_TOTAL_WIDTH - LEFT_MARGIN - RIGHT_MARGIN
CONTENT_START_X = LEFT_MARGIN

# Vertical spacing
TITLE_Y = 40
SUBTITLE_Y = 75
CONTENT_START_Y = 120

# Layout spacing
BOX_GAP = 40
BOX_HEIGHT = 200

# ---- Typography ----
TITLE_FONT_SIZE = 32
SUBTITLE_FONT_SIZE = 16

BOX_TITLE_FONT_SIZE = 12
BOX_BODY_FONT_SIZE = 10

STEP_NUMBER_FONT = 22


# ---- Background ----
BACKGROUND_COLOR = {
    "red": 0.55,
    "green": 0.75,
    "blue": 0.95
}

PROCESS_HEADER_COLOR = {
    "red": 1,
    "green": 0.6,
    "blue": 0
}
PROCESS_BODY_COLOR = {"red": 0.92, "green": 0.92, "blue": 0.92}

# ---- Paragraph Spacing ----
BOX_PARAGRAPH_SPACING = 6   # space between lines (PT)

# ---- Bottom Note ----
BOTTOM_NOTE_FONT_SIZE = 11
BOTTOM_NOTE_Y_OFFSET = 20   # space below boxes


PROCESS_NUMBER_FONT_SIZE = 22


PROCESS_TITLE_FONT_SIZE = 12

FRAMEWORK_ROW_BG_COLOR = {"red": 0.94, "green": 0.94, "blue": 0.94}