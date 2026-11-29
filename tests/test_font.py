from PIL import Image

from pixoohub.sdk.font import _GLYPHS, draw_text, normalize, text_width, wrap


def test_normalize():
    assert normalize("Schöne Grüße – Teil 2") == "SCHONE GRUSSE - TEIL 2"
    assert normalize("Pokémon „Zwei“…") == "POKEMON 'ZWEI'..."
    assert all(c in _GLYPHS for c in normalize("Ärger über Öl, café & ß: [Teil #2] = *Neu*!"))


def test_width_and_wrap_use_normalized_text():
    assert text_width("ß") == text_width("SS")
    assert wrap("Grüße aus Köln", 40) == ["GRUSSE AUS", "KOLN"]


def test_draw_text_pixels():
    img = Image.new("RGB", (16, 8))
    draw_text(img, "Ü", (0, 0), (255, 0, 0))
    ref = Image.new("RGB", (16, 8))
    draw_text(ref, "U", (0, 0), (255, 0, 0))
    assert img.tobytes() == ref.tobytes()
