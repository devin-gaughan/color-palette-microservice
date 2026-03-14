"""
Color Palette Microservice (MS8)
CS 361 - Sprint 3, Big Pool

Returns a mood-based color palette with hex color values.

Endpoints:
    GET /palette?mood=calm     - Palette for a mood
    GET /moods                 - List valid moods
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

PALETTES = {
    "calm": {
        "palette_name": "Tranquil Waters",
        "colors": {
            "background": "#1B2A4A",
            "primary": "#5B8FB9",
            "secondary": "#B6D0E2",
            "accent": "#DDE6ED"
        }
    },
    "energetic": {
        "palette_name": "Blazing Sun",
        "colors": {
            "background": "#2D1B1B",
            "primary": "#E74C3C",
            "secondary": "#F39C12",
            "accent": "#F7DC6F"
        }
    },
    "dark": {
        "palette_name": "Shadow Realm",
        "colors": {
            "background": "#0A0A0A",
            "primary": "#6C3483",
            "secondary": "#2E4053",
            "accent": "#ABB2B9"
        }
    },
    "heroic": {
        "palette_name": "Gilded Valor",
        "colors": {
            "background": "#1A1A2E",
            "primary": "#E2B714",
            "secondary": "#16213E",
            "accent": "#F5F5F5"
        }
    },
    "mystical": {
        "palette_name": "Arcane Dusk",
        "colors": {
            "background": "#0F0C29",
            "primary": "#A855F7",
            "secondary": "#302B63",
            "accent": "#D8B4FE"
        }
    },
    "nature": {
        "palette_name": "Forest Haven",
        "colors": {
            "background": "#1A2E1A",
            "primary": "#27AE60",
            "secondary": "#2ECC71",
            "accent": "#A9DFBF"
        }
    }
}


@app.route("/palette", methods=["GET"])
def get_palette():
    mood = request.args.get("mood", "").strip().lower()

    if not mood:
        return jsonify({
            "error_code": "MISSING_MOOD",
            "message": "mood query parameter is required"
        }), 400

    if mood not in PALETTES:
        return jsonify({
            "error_code": "INVALID_MOOD",
            "message": f"Unknown mood '{mood}'. Valid moods: {', '.join(sorted(PALETTES.keys()))}"
        }), 400

    palette = PALETTES[mood]

    return jsonify({
        "mood": mood,
        "palette_name": palette["palette_name"],
        "colors": palette["colors"]
    }), 200


@app.route("/moods", methods=["GET"])
def list_moods():
    return jsonify({
        "moods": sorted(PALETTES.keys())
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5008, debug=True)
